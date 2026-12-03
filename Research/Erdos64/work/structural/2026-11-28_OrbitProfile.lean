import Mathlib.Data.Int.Basic
import Mathlib.Data.Nat.Prime.Basic

namespace WeightedTreeProfile

def member (n : ℕ) (x : ℤ) : Prop :=
  if h0 : n=0 then x=1 else if h1 : n=1 then x=2 else
  if n%2=0 then
    (3≤x ∧ x≤2*(n:ℤ) ∧ x%4=3) ∨ ∃ y, member (n/2) y ∧ x=2*y
  else
    (5≤x ∧ x≤2*(n:ℤ) ∧ x%4=1) ∨ ∃ y, member ((n+1)/2) y ∧ x=2*y-2
termination_by n
decreasing_by all_goals omega

@[simp] theorem zero (x : ℤ) : member 0 x ↔ x=1 := by rw [member]; simp
@[simp] theorem one (x : ℤ) : member 1 x ↔ x=2 := by rw [member]; simp

theorem even_idx {k : ℕ} (hk : 0<k) (x : ℤ) : member (2*k) x ↔
    (3≤x ∧ x≤4*(k:ℤ) ∧ x%4=3) ∨ ∃ y, member k y ∧ x=2*y := by
  rw [member]
  simp only [dif_neg (by omega : 2*k ≠ 0),dif_neg (by omega : 2*k ≠ 1), Nat.mul_mod_right,
    if_true, Nat.mul_div_cancel_left _ (by decide : 0<2)]
  constructor <;> rintro (h|h) <;> first | right; exact h | left; obtain ⟨ha,hb,hc⟩ := h; exact ⟨ha,by omega,hc⟩

theorem odd_idx {k : ℕ} (x : ℤ) : member (2*k+1) x ↔
    (5≤x ∧ x≤4*(k:ℤ)+2 ∧ x%4=1) ∨ ∃ y, member (k+1) y ∧ x=2*y-2 := by
  by_cases h : k=0
  · subst k; simp; omega
  rw [member]
  simp only [dif_neg (by omega : 2*k+1 ≠ 0),dif_neg (by omega : 2*k+1 ≠ 1),
    if_neg (by omega : (2*k+1)%2 ≠ 0), show (2*k+1+1)/2=k+1 by omega]
  constructor <;> rintro (a|a) <;> first | right; exact a | left; obtain ⟨ha,hb,hc⟩ := a; exact ⟨ha,by omega,hc⟩

def dyadic (x : ℤ) : Prop := ∃ k : ℕ, x = 2^k

private theorem twice {x : ℤ} : dyadic (2*x) ↔ dyadic x := by
  constructor
  · rintro ⟨k,h⟩; cases k with
    | zero => simp at h; omega
    | succ k => rw [pow_succ] at h; exact ⟨k,by omega⟩
  · rintro ⟨k,rfl⟩; exact ⟨k+1,by rw [pow_succ]; omega⟩

private theorem commonSmall {n : ℕ} (h : 0<n) :
    member n 2 ∨ member n 3 ∨ member n 5 := by
  by_cases oneN : n=1
  · simp [oneN]
  by_cases parity : n%2=0
  · have eq : n=2*(n/2) := by omega
    right; left; rw [eq]; apply (even_idx (by omega) _).mpr; left; refine ⟨by decide,?_,by decide⟩
    have : (0:ℤ) < (n/2:ℕ) := by exact_mod_cast (show 0<n/2 by omega)
    omega
  · have eq : n=2*(n/2)+1 := by omega
    right; right; rw [eq]; apply (odd_idx _).mpr; left; refine ⟨by decide,?_,by decide⟩
    have : (0:ℤ) < (n/2:ℕ) := by exact_mod_cast (show 0<n/2 by omega)
    omega

theorem power_in_each {n : ℕ} (h : 0<n) : ∃ x, member n x ∧ dyadic x := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases parity : n%2=0
    · obtain ⟨x,hx,dx⟩ := ih (n/2) (by omega) (by omega)
      have eq : n=2*(n/2) := by omega
      exact ⟨2*x,eq ▸ (even_idx (by omega) _).mpr (Or.inr ⟨x,hx,rfl⟩),twice.mpr dx⟩
    · have eq : n=2*(n/2)+1 := by omega
      obtain h2|h3|h5 := commonSmall (n := n/2+1) (by omega)
      · exact ⟨2,eq ▸ (odd_idx _).mpr (Or.inr ⟨2,h2,by decide⟩),1,by decide⟩
      · exact ⟨4,eq ▸ (odd_idx _).mpr (Or.inr ⟨3,h3,by decide⟩),2,by decide⟩
      · exact ⟨8,eq ▸ (odd_idx _).mpr (Or.inr ⟨5,h5,by decide⟩),3,by decide⟩

/-- The cross-parity induction used in the weighted-tree profile classification. -/
theorem sum_sub_two {i j : ℕ} (ip : 0<i) (jp : 0<j) :
    ∃ a b, member i a ∧ member j b ∧ dyadic (a+b-2) := by
  by_cases i1 : i=1
  · obtain ⟨x,hx,dx⟩ := power_in_each jp
    exact ⟨2,x,by simp [i1],hx,by simpa using dx⟩
  by_cases j1 : j=1
  · obtain ⟨x,hx,dx⟩ := power_in_each ip
    exact ⟨x,2,hx,by simp [j1],by simpa using dx⟩
  have eqEven (n : ℕ) (h : n%2=0) : n=2*(n/2) := by omega
  have eqOdd (n : ℕ) (h : n%2≠0) : n=2*(n/2)+1 := by omega
  have smallE (n : ℕ) (h : 0<n) (ev : n%2=0) : member n 3 := by
    rcases n with _|_|n <;> try omega
    rw [eqEven _ ev]; apply (even_idx (by omega) _).mpr; left
    have : 1≤((n+2)/2:ℕ) := by omega
    exact ⟨by decide,by omega,by decide⟩
  have smallO (n : ℕ) (h : 1<n) (od : n%2≠0) : member n 5 := by
    rw [eqOdd _ od]; apply (odd_idx _).mpr; left
    have : (0:ℤ)<(n/2:ℕ) := by exact_mod_cast (show 0<n/2 by omega)
    exact ⟨by decide,by omega,by decide⟩
  by_cases ei : i%2=0 <;> by_cases ej : j%2=0
  · exact ⟨3,3,smallE _ ip ei,smallE _ jp ej,2,by decide⟩
  · obtain ⟨a,b,ha,hb,dd⟩ := sum_sub_two (i := i/2) (j := j/2+1) (by omega) (by omega)
    refine ⟨2*a,2*b-2,eqEven _ ei ▸ (even_idx (by omega) _).mpr (Or.inr ⟨a,ha,rfl⟩),
      eqOdd _ ej ▸ (odd_idx _).mpr (Or.inr ⟨b,hb,rfl⟩),?_⟩
    exact (show 2*a+(2*b-2)-2=2*(a+b-2) by omega) ▸ twice.mpr dd
  · obtain ⟨a,b,ha,hb,dd⟩ := sum_sub_two (i := i/2+1) (j := j/2) (by omega) (by omega)
    refine ⟨2*a-2,2*b,eqOdd _ ei ▸ (odd_idx _).mpr (Or.inr ⟨a,ha,rfl⟩),
      eqEven _ ej ▸ (even_idx (by omega) _).mpr (Or.inr ⟨b,hb,rfl⟩),?_⟩
    exact (show 2*a-2+2*b-2=2*(a+b-2) by omega) ▸ twice.mpr dd
  · exact ⟨5,5,smallO _ (by omega) ei,smallO _ (by omega) ej,3,by decide⟩
termination_by i+j
decreasing_by all_goals omega

def parent (n : ℕ) : ℕ :=
  if h : n=0 then 0 else if n%2=1 then 0 else if n%4=2 then 1 else 2*parent (n/2)
termination_by n
decreasing_by omega

theorem parentOdd (k : ℕ) : parent (2*k+1)=0 := by
  rw [parent]; simp [show (2*k+1)%2=1 by omega]

theorem parentEvenOdd {k : ℕ} (h : k%2=1) : parent (2*k)=1 := by
  rw [parent]; simp [show 2*k≠0 by omega,show (2*k)%4=2 by omega]

theorem parentEvenEven {k : ℕ} (h : k%2=0) (p : 0<k) : parent (2*k)=2*parent k := by
  rw [parent]; simp [show 2*k≠0 by omega,show (2*k)%4≠2 by omega]

theorem parent_bounds {n : ℕ} (p : 0<n) : parent n < n ∧ (n%2=0 → 0<parent n) := by
  rw [parent]; simp only [dif_neg (by omega : n≠0)]
  split <;> rename_i q
  · omega
  split <;> rename_i s
  · omega
  have ih := parent_bounds (n:=n/2) (by omega)
  omega
termination_by n
decreasing_by omega

def hit (n m : ℕ) : Prop := ∃ a b, member n a ∧ member m b ∧ dyadic (a+b)

private theorem threeE {n : ℕ} (pos : 0<n) (parity : n%2=0) : member n 3 := by
  have h : n=2*(n/2) := by omega
  rw [h]; apply (even_idx (by omega) _).mpr; left
  have : 0<(n/2:ℕ) := by omega
  exact ⟨by decide,by omega,by decide⟩

private theorem fiveO {n : ℕ} (pos : 1<n) (parity : n%2=1) : member n 5 := by
  have h : n=2*(n/2)+1 := by omega
  rw [h]; apply (odd_idx _).mpr; left
  have : 0<(n/2:ℕ) := by omega
  exact ⟨by decide,by omega,by decide⟩

/-- A branch with the largest index has at most one possible partner with
an index no larger than its own. -/
theorem only_parent {n m : ℕ} (ordered : m≤n) (avoid : ¬ hit n m) :
    0<n ∧ m=parent n := by
  by_cases nz : n=0
  · have mz : m=0 := by omega
    exact (avoid ⟨1,1,by simp [nz],by simp [mz],1,by decide⟩).elim
  refine ⟨by omega,?_⟩
  by_cases ne : n%2=0
  · by_cases mz : m=0
    · exact (avoid ⟨3,1,threeE (by omega) ne,by simp [mz],2,by decide⟩).elim
    by_cases me : m%2=0
    · have nE : n=2*(n/2) := by omega
      have mE : m=2*(m/2) := by omega
      have sub : ¬hit (n/2) (m/2) := by
        rintro ⟨a,b,ha,hb,dd⟩
        exact avoid ⟨2*a,2*b,nE ▸ (even_idx (by omega) _).mpr (Or.inr ⟨a,ha,rfl⟩),
          mE ▸ (even_idx (by omega) _).mpr (Or.inr ⟨b,hb,rfl⟩),
          (show 2*a+2*b=2*(a+b) by omega) ▸ twice.mpr dd⟩
      have shorter := (only_parent (n:=n/2) (m:=m/2) (by omega) sub).2
      have kp : n/2%2=0 := by
        by_contra! bad
        have ko : n/2=2*(n/2/2)+1 := by omega
        have h := parentOdd (n/2/2)
        rw [←ko] at h
        omega
      have pf := parentEvenEven kp (by omega : 0<n/2)
      rw [←nE] at pf
      omega
    · by_cases unit : m=1
      · have nE : n=2*(n/2) := by omega
        by_cases half : n/2%2=1
        · have pf := parentEvenOdd half
          rw [←nE] at pf
          exact unit.trans pf.symm
        · have six : member n 6 := nE ▸ (even_idx (by omega) _).mpr
            (Or.inr ⟨3,threeE (by omega) (by omega),by decide⟩)
          exact (avoid ⟨6,2,six,by simp [unit],3,by decide⟩).elim
      · exact (avoid ⟨3,5,threeE (by omega) ne,fiveO (by omega) (by omega),3,by decide⟩).elim
  · have nO : n=2*(n/2)+1 := by omega
    by_cases mz : m=0
    · have pf := parentOdd (n/2)
      rw [←nO] at pf
      exact mz.trans pf.symm
    by_cases me : m%2=0
    · exact (avoid ⟨5,3,fiveO (by omega) (by omega),threeE (by omega) me,3,by decide⟩).elim
    have mO : m=2*(m/2)+1 := by omega
    obtain ⟨a,b,ha,hb,dd⟩ := sum_sub_two (i:=n/2+1) (j:=m/2+1) (by omega) (by omega)
    exact (avoid ⟨2*a-2,2*b-2,nO ▸ (odd_idx _).mpr (Or.inr ⟨a,ha,rfl⟩),
      mO ▸ (odd_idx _).mpr (Or.inr ⟨b,hb,rfl⟩),
      (show 2*a-2+(2*b-2)=2*(a+b-2) by omega) ▸ twice.mpr dd⟩).elim
termination_by n
decreasing_by omega

theorem extend_profile {n : ℕ} (pos : 0<n) {x : ℤ} (reach : member (n+1) x) :
    ∃ y, (member n y ∨ member (parent n) y) ∧ x=y+2 := by
  by_cases parity : n%2=0
  · have nE : n=2*(n/2) := by omega
    have kp : 0<n/2 := by omega
    have child : member (2*(n/2)+1) x := by simpa [←nE] using reach
    rcases (odd_idx _).mp child with h | ⟨a,ha,ax⟩
    · refine ⟨x-2,Or.inl (nE ▸ (even_idx kp _).mpr (Or.inl ?_)),by omega⟩
      omega
    · obtain ⟨b,hb,ab⟩ := extend_profile kp ha
      refine ⟨2*b,?_,by omega⟩
      rcases hb with hb|hb
      · exact Or.inl (nE ▸ (even_idx kp _).mpr (Or.inr ⟨b,hb,rfl⟩))
      right
      by_cases kEven : n/2%2=0
      · have pf := parentEvenEven kEven kp
        rw [←nE] at pf
        rw [pf]
        exact (even_idx ((parent_bounds kp).2 kEven) _).mpr (Or.inr ⟨b,hb,rfl⟩)
      · have kOdd : n/2=2*(n/2/2)+1 := by omega
        have f0 := parentOdd (n/2/2)
        rw [←kOdd] at f0
        have f1 := parentEvenOdd (show n/2%2=1 by omega)
        rw [←nE] at f1
        simp [f0] at hb
        simp [f1,hb]
  · have nO : n=2*(n/2)+1 := by omega
    have eq : n+1=2*(n/2+1) := by omega
    rw [eq] at reach
    rcases (even_idx (by omega) _).mp reach with h|⟨a,ha,ax⟩
    · by_cases tiny : x=3
      · refine ⟨1,Or.inr ?_,by omega⟩
        rw [nO,parentOdd]; simp
      · refine ⟨x-2,Or.inl (nO ▸ (odd_idx _).mpr (Or.inl ?_)),by omega⟩
        omega
    · exact ⟨2*a-2,Or.inl (nO ▸ (odd_idx _).mpr (Or.inr ⟨a,ha,rfl⟩)),by omega⟩
termination_by n
decreasing_by omega

inductive Branch where
  | one | two | fork (left right : Branch)

def Branch.reaches : Branch → ℤ → Prop
  | .one, x => x=1
  | .two, x => x=2
  | .fork left right, x => ∃ y, (left.reaches y ∨ right.reaches y) ∧ x=y+2

def clash (u v : Branch) := ∃ x y, u.reaches x ∧ v.reaches y ∧ dyadic (x+y)

def Branch.clean : Branch → Prop
  | .one | .two => True
  | .fork a b => a.clean ∧ b.clean ∧ ¬clash a b

private theorem no_hit {u v : Branch} {i j : ℕ} (a : ∀ x, member i x → u.reaches x)
    (b : ∀ x, member j x → v.reaches x) (clean : ¬clash u v) : ¬hit i j := by
  rintro ⟨x,y,hx,hy,power⟩
  exact clean ⟨x,y,a _ hx,b _ hy,power⟩

private theorem hit_swap {i j : ℕ} (h : hit i j) : hit j i := by
  obtain ⟨a,b,ha,hb,dd⟩ := h
  exact ⟨b,a,hb,ha,by simpa [add_comm] using dd⟩

theorem branch_profile (u : Branch) (safe : u.clean) :
    ∃ n : ℕ, ∀ x, member n x → u.reaches x := by
  induction u with
  | one => exact ⟨0,fun x hx => (zero x).mp hx⟩
  | two => exact ⟨1,fun x hx => (one x).mp hx⟩
  | fork a b ia ib =>
    obtain ⟨ca,cb,no⟩ := safe
    obtain ⟨i,ai⟩ := ia ca
    obtain ⟨j,bj⟩ := ib cb
    have noij := no_hit ai bj no
    by_cases le : j≤i
    · obtain ⟨p,eq⟩ := only_parent le noij
      refine ⟨i+1,fun x hx => ?_⟩
      obtain ⟨y,hy,eqx⟩ := extend_profile p hx
      exact ⟨y,hy.elim (fun h => Or.inl (ai _ h)) (fun h => Or.inr (bj _ (eq ▸ h))),eqx⟩
    · obtain ⟨p,eq⟩ := only_parent (by omega : i≤j) (fun h => noij (hit_swap h))
      refine ⟨j+1,fun x hx => ?_⟩
      obtain ⟨y,hy,eqx⟩ := extend_profile p hx
      exact ⟨y,hy.elim (fun h => Or.inr (bj _ h)) (fun h => Or.inl (ai _ (eq ▸ h))),eqx⟩

/-- Every weighted finite tree with an internal vertex of degree three,
rooted at one such vertex with pendant lengths one or two and all internal
edges of length two, has a dyadic leaf-to-leaf path. -/
theorem weighted_tree (a b c : Branch) :
    ¬ (a.clean ∧ b.clean ∧ c.clean ∧ ¬clash a b ∧ ¬clash b c ∧ ¬clash c a) := by
  rintro ⟨ca,cb,cc,ab,bc,zz⟩
  obtain ⟨i,hi⟩ := branch_profile a ca
  obtain ⟨j,hj⟩ := branch_profile b cb
  obtain ⟨k,hk⟩ := branch_profile c cc
  have hij := no_hit hi hj ab
  have hjk := no_hit hj hk bc
  have hki := no_hit hk hi zz
  have lemma1 {u v : ℕ} (le : u≤v) (no : ¬hit u v) : u=parent v ∧ u<v := by
    obtain ⟨p,eq⟩ := only_parent le (fun h => no (hit_swap h))
    exact ⟨eq,eq ▸ (parent_bounds p).1⟩
  have comparable {u v : ℕ} (no : ¬hit u v) :
      (u=parent v ∧ u<v) ∨ (v=parent u ∧ v<u) := by
    rcases le_total u v with h|h
    · exact Or.inl (lemma1 h no)
    · exact Or.inr (lemma1 h (fun p => no (hit_swap p)))
  rcases comparable hij with a|a <;> rcases comparable hjk with b|b <;>
    rcases comparable hki with c|c <;> omega

#print axioms sum_sub_two
#print axioms only_parent
#print axioms extend_profile
#print axioms weighted_tree
end WeightedTreeProfile
