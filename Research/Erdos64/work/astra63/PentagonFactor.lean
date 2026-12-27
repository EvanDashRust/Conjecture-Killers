import Std

/-!
Finite arithmetic and terminal-order certificates for the pentagon factor proof.
Graph contraction, sparse path selection, the geometric rotation, and the physical
realization of the two-triangle switch are hypotheses of these reductions.
-/
namespace Erdos64.Pentagon

def Power (d : Nat) := ∃ j : Nat, d = 2^j

def Hits (h t : Nat) : Prop :=
  ∃ i j : Nat, i ≤ h-t ∧ j ≤ t ∧ Power (2*h+t+3*i+j)

def Miss (h t : Nat) : Prop := 3 ≤ h ∧ t ≤ h ∧ ¬ Hits h t

theorem nextPower (x : Nat) (pos : 0 < x) :
    ∃ d : Nat, Power d ∧ x ≤ d ∧ d ≤ 2*x := by
  induction x with
  | zero => omega
  | succ x ih =>
    by_cases hx : x = 0
    · exact ⟨1, ⟨0, rfl⟩, by omega, by omega⟩
    obtain ⟨d, ⟨j, hd⟩, _, _⟩ := ih (by omega)
    by_cases eq : d = x
    · exact ⟨2*d, ⟨j+1, by rw [Nat.pow_succ, ← hd, Nat.mul_comm]⟩, by omega, by omega⟩
    exact ⟨d, ⟨j, hd⟩, by omega, by omega⟩

theorem realize {d h t : Nat} (t2 : 2 ≤ t) (fit : t ≤ h)
    (lo : 2*h+t ≤ d) (hi : d ≤ 5*h-t) (p : Power d) : Hits h t := by
  let r := d-(2*h+t)
  by_cases b : r / 3 ≤ h-t
  · refine ⟨r/3, r%3, b, by omega, ?_⟩
    have : 2*h+t+3*(r/3)+r%3 = d := by unfold r; omega
    rw [this]
    exact p
  · refine ⟨h-t, d-(2*h+t+3*(h-t)), by omega, by unfold r at b; omega, ?_⟩
    have : 2*h+t+3*(h-t)+(d-(2*h+t+3*(h-t))) = d := by unfold r at b; omega
    rw [this]
    exact p

theorem dense {h t : Nat} (a : 2 ≤ t) (b : 3*t ≤ h) : Hits h t := by
  obtain ⟨d,p,u,v⟩ := nextPower (2*h+t) (by omega)
  exact realize a (by omega) u (by omega) p

theorem small {h t : Nat} (miss : Miss h t) (lo : 2 ≤ t) (hi : t ≤ 3) :
    h = 3 ∧ t = 3 := by
  rcases miss with ⟨order, fit, none⟩
  by_cases large : 3*t ≤ h
  · exact False.elim (none (dense lo large))
  by_cases eq : h = 3 ∧ t = 3
  · exact eq
  exfalso
  apply none
  by_cases b : h = 3
  · exact realize (d := 8) lo fit (by omega) (by omega) ⟨3, rfl⟩
  by_cases c : h ≤ 6
  · exact realize (d := 16) lo fit (by omega) (by omega) ⟨4, rfl⟩
  exact realize (d := 32) lo fit (by omega) (by omega) ⟨5, rfl⟩

theorem oneBad {h : Nat} (miss : Miss h 1) :
    h = 5 ∨ 8 ≤ h := by
  rcases miss with ⟨order, _, none⟩
  by_cases e : h = 5 ∨ 8 ≤ h
  · exact e
  exfalso
  apply none
  have : h = 3 ∨ h = 4 ∨ h = 6 ∨ h = 7 := by omega
  rcases this with e|e|e|e <;> subst h
  · exact ⟨0, 1, by decide, by decide, 3, rfl⟩
  · exact ⟨2, 1, by decide, by decide, 4, rfl⟩
  · exact ⟨1, 0, by decide, by decide, 4, rfl⟩
  · exact ⟨0, 1, by decide, by decide, 4, rfl⟩

theorem square {t : Nat} (miss : Miss 4 t) : False := by
  rcases miss with ⟨h, fit, none⟩
  by_cases a : 2 ≤ t
  · exact none (realize (d := 16) a fit (by omega) (by omega) ⟨4, rfl⟩)
  apply none
  have : t = 0 ∨ t = 1 := by omega
  rcases this with e|e <;> subst t
  · exact ⟨0, 0, by decide, by decide, 3, rfl⟩
  · exact ⟨2, 1, by decide, by decide, 4, rfl⟩

theorem oldSuffix {h r f : Nat} (miss : Miss h (r+f))
    (has : 1 ≤ r) (spacing : 7*(r-1)+3 ≤ h) (bit : f ≤ 1) :
    r = 1 ∧ f = 0 := by
  by_cases many : 2 ≤ r
  · exact False.elim (miss.2.2 (dense (by omega) (by omega)))
  by_cases b : f = 0
  · omega
  have := small miss (by omega) (by omega)
  omega

/-- r counts the old bad turns strictly inside this suffix.
s is the last old bad turn (zero if there is none). -/
def History (m s i r : Nat) :=
  (r = 0 ↔ s ≤ i) ∧ (0 < r → 7*(r-1)+3 ≤ m-i+1)

/-- p,q are the pivots of the two good exits, u counts the old bad turns
strictly between them, and d is the original bad bit at q. F and B measure
the new forward and backward turns, with zero meaning good. -/
theorem clearance {m s p q rp rq u d fp fq bq : Nat}
    (order : p < q) (past : q+1 < m)
    (hp : History m s p rp) (hq : History m s q rq)
    (sum : rp = u+d+rq) (before : s < q → d = 0)
    (atLast : q = s → d = 1) (rot : q = s → bq ≠ 0)
    (bits : fp ≤ 1 ∧ fq ≤ 1 ∧ bq ≤ 1)
    (angle : d = 0 → 1 ≤ fq+bq)
    (left : Miss (m-p+1) (rp+fp))
    (right : Miss (m-q+1) (rq+fq))
    (middle : Miss (q-p+2) (u+1+fp+bq)) :
    s ≤ p ∧ 7 ≤ m-s := by
  have late : s ≤ p := by
    by_cases first : s ≤ p
    · exact first
    have pos : 1 ≤ rp := by have := hp.1; omega
    have l := oldSuffix left pos (hp.2 pos) bits.1
    have bad : u = 1 ∨ bq = 1 := by
      by_cases early : q < s
      · have posq : 1 ≤ rq := by have := hq.1; omega
        have z := oldSuffix right posq (hq.2 posq) bits.2.1
        have := angle (by omega)
        omega
      by_cases eq : q = s
      · have := rot eq
        omega
      have := before (by omega)
      have := hq.1
      omega
    have only := small middle (by omega) (by omega)
    have e : q = s := by
      have := hq.1
      omega
    have := atLast e
    omega
  have z := hp.1.mpr late
  have d0 := before (by omega)
  have turn := angle d0
  have single : u+1+fp+bq = 1 ∨ (q-p+2 = 3 ∧ u+1+fp+bq = 3) := by
    by_cases g : u+1+fp+bq = 1
    · exact Or.inl g
    exact Or.inr (small middle (by omega) (by omega))
  refine ⟨late, ?_⟩
  rcases single with good | triangle
  · rw [good] at middle
    have y := oneBad middle
    rw [show rq+fq = 1 by omega] at right
    have x := oneBad right
    omega
  · rw [show rp+fp = 1 by omega] at left
    have x := oneBad left
    by_cases t : m-q+1 = 4
    · rw [t] at right
      exact (square right).elim
    omega

theorem spareExit {m s i r f : Nat}
    (far : 7 ≤ m-s) (hp : History m s i r)
    (more : 0 < r → 7*(r-1)+(m-s)+2 ≤ m-i+1) (bit : f ≤ 1)
    (miss : Miss (m-i+1) (r+1+f)) :
    s ≤ i ∧ f = 0 := by
  by_cases h : 0 < r
  · have := more h
    exact False.elim (miss.2.2 (dense (by omega) (by omega)))
  have := hp.1
  by_cases endGood : f = 0
  · omega
  have := small miss (by omega) (by omega)
  omega

structure Pivot where
  i : Nat
  f : Nat
  b : Nat
  fBit : f ≤ 1
  bBit : b ≤ 1

def Compatible (s : Nat) (p : Pivot) : Prop :=
  s ≤ p.i ∧ (s < p.i → 1 ≤ p.f+p.b)

def Middle (p q : Pivot) : Prop :=
  p.i < q.i ∧ Miss (q.i-p.i+2) (1+p.f+q.b)

def Triangle (p q : Pivot) : Prop :=
  q.i = p.i+1 ∧ p.f = 1 ∧ q.b = 1

theorem pairRule {p q : Pivot} (h : Middle p q) :
    (p.f = 0 ∧ q.b = 0) ∨ Triangle p q := by
  obtain ⟨_, miss⟩ := h
  have hip := p.fBit
  have hiq := q.bBit
  unfold Triangle
  by_cases t : 1+p.f+q.b = 1
  · omega
  have := small miss (by omega) (by omega)
  omega

theorem lastFour {s : Nat} {a b c d : Pivot}
    (ha : Compatible s a) (hb : Compatible s b)
    (hc : Compatible s c) (hd : Compatible s d)
    (gb : b.f = 0) (gc : c.f = 0)
    (ad : Middle a d) (ac : Middle a c ∨ Middle c a)
    (bd : Middle b d ∨ Middle d b)
    (apart : Triangle a d → ¬ Triangle b d ∧ ¬ Triangle d b) : False := by
  rcases pairRule ad with good | bad
  · rcases ac with ac | ca
    · have angle := hc.2 (Nat.lt_of_le_of_lt ha.1 ac.1)
      have r := pairRule ac
      unfold Triangle at r
      omega
    · have angle := ha.2 (Nat.lt_of_le_of_lt hc.1 ca.1)
      have r := pairRule ca
      unfold Triangle at r
      omega
  · rcases bd with bd | db
    · have r := (pairRule bd).resolve_right (apart bad).1
      unfold Triangle at bad
      omega
    · have angle := hb.2 (Nat.lt_of_le_of_lt hd.1 db.1)
      have r := (pairRule db).resolve_right (apart bad).2
      omega

#print axioms nextPower
#print axioms realize
#print axioms dense
#print axioms small
#print axioms oneBad
#print axioms square
#print axioms oldSuffix
#print axioms clearance
#print axioms spareExit
#print axioms pairRule
#print axioms lastFour

end Erdos64.Pentagon
