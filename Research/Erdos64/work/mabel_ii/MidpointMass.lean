import Std

/-! Both halves of a set on a dyadic circle. Positions are ordinary
natural representatives below n. No fields or polynomial encodings
are used. -/
namespace Erdos64.MabelII.MidpointMass

open Classical

noncomputable def mass (A : Nat → Prop) : Nat → Nat
  | 0 => 0
  | n+1 => mass A n + if A n then 1 else 0

def carries (n : Nat) (A B : Nat → Prop) :=
  ∀ x y z, x < n → y < n → z < n → A x → A y →
    (2*z) % n = (x+y) % n → B z

def shift (A : Nat → Prop) (j : Nat) (x : Nat) := A (j+x)
def side (A : Nat → Prop) (r : Nat) (x : Nat) := A (2*x+r)

theorem mass_shift (A : Nat → Prop) (j n : Nat) :
    mass A (j+n) = mass A j + mass (shift A j) n := by
  induction n with
  | zero => simp [mass]
  | succ n ih =>
    rw [← Nat.add_assoc, mass, ih]
    by_cases e : A (j+n) <;> simp [mass,shift,Nat.add_assoc,e]

theorem mass_side (A : Nat → Prop) (n : Nat) :
    mass A (2*n) = mass (side A 0) n + mass (side A 1) n := by
  induction n with
  | zero => simp [mass]
  | succ n ih =>
    rw [show 2*(n+1) = 2*n+1+1 by omega]
    by_cases h1 : A (2*n) <;> by_cases h2 : A (2*n+1) <;>
      simp [mass,ih,side,Nat.add_zero,h1,h2] <;> omega

theorem mass_all {A : Nat → Prop} {n : Nat} (h : ∀ j, j < n → A j) :
    mass A n = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have h' : A n := h n (by omega)
    simp [mass,h',ih (fun j hj => h j (by omega))]

theorem reverse_count (A B : Nat → Prop) (n : Nat)
    (h : ∀ x, x < n → A x → ¬B (n-1-x)) :
    mass A n + mass B n ≤ n := by
  induction n generalizing B with
  | zero => simp [mass]
  | succ n ih =>
    have u := ih (shift B 1) (by
      intro x hx ax
      unfold shift
      rw [show 1 + (n-1-x) = n+1-1-x by omega]
      exact h x (by omega) ax)
    have w : A n → ¬B 0 := by simpa using h n (by omega)
    have b := mass_shift B 1 n
    rw [Nat.add_comm 1 n] at b
    rw [b]
    simp only [mass]
    split <;> split <;> first | omega | contradiction | solve_by_elim

theorem cover {n : Nat} (hn : 0 < n) (A : Nat → Prop)
    (large : n < 2 * mass A n) (t : Nat) :
    ∃ x y, x < n ∧ y < n ∧ A x ∧ A y ∧ (x+y)%n=t%n := by
  let r := t % n
  have hr : r < n := Nat.mod_lt t hn
  apply Classical.byContradiction
  intro neg
  have lo := reverse_count A A (r+1) (by
    intro x hx ax ay
    apply neg
    refine ⟨x, r+1-1-x, by omega, by omega, ax, ay, ?_⟩
    rw [show x+(r+1-1-x)=r by omega, Nat.mod_eq_of_lt hr])
  let l := n-(r+1)
  have hi := reverse_count (shift A (r+1)) (shift A (r+1)) l (by
    intro x hx ax ay
    apply neg
    have hl : r+1+l=n := by unfold l; omega
    refine ⟨r+1+x, r+1+(l-1-x), by omega, by omega, ax, ay, ?_⟩
    rw [show (r+1+x)+(r+1+(l-1-x))=r+n by omega, Nat.add_mod_right,
        Nat.mod_eq_of_lt hr])
  have add := mass_shift A (r+1) l
  have hl : r+1+l=n := by unfold l; omega
  rw [hl] at add
  omega

theorem side_carries {A B : Nat → Prop} {n : Nat} (h : carries (2*n) A B)
    {r : Nat} (u : r ≤ 1) :
    carries n (side A r) (side B r) := by
  intro x y z hx hy hz ax ay e
  apply h (2*x+r) (2*y+r) (2*z+r) (by omega) (by omega) (by omega) ax ay
  rw [show 2*x+r+(2*y+r)=2*((x+y)+r) by omega,
      Nat.mul_mod_mul_left, Nat.mul_mod_mul_left,
      Nat.add_mod (2*z) r n, Nat.add_mod (x+y) r n, e]

theorem full {A B : Nat → Prop} {n : Nat} (hn : 0 < n)
    (h : carries (2*n) A B) {r : Nat} (u : r ≤ 1)
    (big : n < 2 * mass (side A r) n) :
    mass B (2*n) = 2*n := by
  apply mass_all
  intro z hz
  obtain ⟨x,y,hx,hy,ax,ay,e⟩ := cover hn (side A r) big (z+n-r)
  apply h (2*x+r) (2*y+r) z (by omega) (by omega) hz ax ay
  rw [show 2*x+r+(2*y+r)=2*((x+y)+r) by omega,
      Nat.mul_mod_mul_left, Nat.mul_mod_mul_left,
      Nat.add_mod (x+y) r n, e, ← Nat.add_mod,
      show z+n-r+r=z+n by omega, Nat.add_mod_right]

theorem doubling (k : Nat) {A B : Nat → Prop} (h : carries (2^k) A B) :
    min (2^k) (2 * mass A (2^k)) ≤ mass B (2^k) := by
  induction k generalizing A B with
  | zero =>
    have w : A 0 → B 0 := fun a => h 0 0 0 (by decide) (by decide) (by decide) a a rfl
    simp only [Nat.pow_zero, mass]
    split <;> split <;> first | omega | contradiction | solve_by_elim
  | succ k ih =>
    rw [Nat.pow_succ, Nat.mul_comm] at h ⊢
    have hn : 0 < 2^k := Nat.two_pow_pos k
    by_cases u : 2^k < 2 * mass (side A 0) (2^k)
    · rw [full hn h (by decide : 0 ≤ 1) u]
      omega
    by_cases v : 2^k < 2 * mass (side A 1) (2^k)
    · rw [full hn h (by decide : 1 ≤ 1) v]
      omega
    have a := ih (side_carries h (by decide : 0 ≤ 1))
    have b := ih (side_carries h (by decide : 1 ≤ 1))
    rw [mass_side, mass_side B]
    omega

#print axioms doubling
def twice (U : Nat → Prop) (m z : Nat) : Prop :=
  U (if z < m then z else z-m)

theorem mass_congr {A B : Nat → Prop} {n : Nat}
    (h : ∀ i, i < n → (A i ↔ B i)) : mass A n = mass B n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have t := ih (fun i u => h i (by omega))
    have b := h n (by omega)
    by_cases e : B n <;> simp [mass,t,b,e]

theorem doubled_mass (U : Nat → Prop) (m : Nat) :
    mass (twice U m) (2*m) = 2*mass U m := by
  have a : mass (twice U m) m = mass U m := by
    apply mass_congr
    intro i hi
    simp [twice,hi]
  have b : mass (shift (twice U m) m) m = mass U m := by
    apply mass_congr
    intro i _
    simp [shift,twice,show ¬m+i<m by omega]
  rw [show 2*m=m+m by omega,mass_shift,a,b]
  omega

theorem fold {m x y z : Nat} (ax : x < 2*m) (ay : y < 2*m)
    (az : z < 2*m) (e : (2*z)%(2*m)=(x+y)%(2*m)) :
    let j := if z < m then z else z-m
    j < m ∧ (x+y=2*j ∨ x+y=2*j+2*m) := by
  intro j
  have hj : j < m := by unfold j; split <;> omega
  have f : (2*z)%(2*m)=2*j := by
    unfold j
    split
    · exact Nat.mod_eq_of_lt (by omega)
    · rw [Nat.mod_eq_sub_mod (by omega : 2*m ≤ 2*z), Nat.mod_eq_of_lt (by omega)]
      omega
  rw [f] at e
  refine ⟨hj,?_⟩
  by_cases p : x+y<2*m
  · rw [Nat.mod_eq_of_lt p] at e
    omega
  · rw [Nat.mod_eq_sub_mod (by omega : 2*m ≤ x+y), Nat.mod_eq_of_lt (by omega)] at e
    omega

/-- The price coordinates are m+x,m+y. The earlier block has sites
j < m. The two line tests are exactly the two possible offsets. -/
theorem two_shifts (k : Nat) (A U : Nat → Prop)
    (h : ∀ x y j, x < 2*2^k → y < 2*2^k → j < 2^k →
         A x → A y →
         ((2^k+x)+(2^k+y)=2*j+2*2^k ∨
          (2^k+x)+(2^k+y)=2*j+4*2^k) → U j) :
    min (2^k) (mass A (2*2^k)) ≤ mass U (2^k) := by
  have r : carries (2^(k+1)) A (twice U (2^k)) := by
    rw [Nat.pow_succ,Nat.mul_comm]
    intro x y z hx hy hz ax ay e
    obtain ⟨hj,b⟩ := fold hx hy hz e
    exact h x y _ hx hy hj ax ay (by omega)
  have out := doubling (k+1) r
  rw [Nat.pow_succ,Nat.mul_comm,doubled_mass] at out
  omega

#print axioms two_shifts

end Erdos64.MabelII.MidpointMass
