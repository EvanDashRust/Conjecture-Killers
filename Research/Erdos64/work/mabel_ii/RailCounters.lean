import Std

/-!
A finite counter inequality for unbounded rail depth. This file checks the
base-four version. Each list describes all moves of one size class on an
arbitrary segment. The state before that segment need not vanish.
-/

namespace Erdos64.MabelII.RailCounters

structure Move where
  active : Nat
  reset : Bool
  cause : Nat

abbrev State := Nat → Nat

def limit (a i : Nat) := a * 2^i

def tick (c : State) (x : Move) : State :=
  fun i => if i < x.active then (if x.reset then 0 else c i + 1) else c i

def bounded (a k : Nat) (c : State) :=
  ∀ i, i ≤ k → c i ≤ limit a i

def legal (a k : Nat) : State → List Move → Prop
  | c, [] => bounded a k c
  | c, x :: xs =>
    bounded a k c ∧
    (x.reset = true → x.cause < x.active ∧ x.active ≤ k ∧
      c x.cause = limit a x.cause) ∧
    legal a k (tick c x) xs

def charges (i : Nat) : List Move → Nat
  | [] => 0
  | x :: xs => (if x.reset = true ∧ x.cause = i then 1 else 0) + charges i xs

def bad (k : Nat) : List Move → Nat
  | [] => 0
  | x :: xs => (if x.reset = true ∨ k < x.active then 1 else 0) + bad k xs

def resets : List Move → Nat
  | [] => 0
  | x :: xs => (if x.reset then 1 else 0) + resets xs

variable {a k : Nat} {c : State} {xs : List Move}

def stepRule (a : Nat) (c : State) (x : Move) :=
  if x.reset then x.cause < x.active ∧ c x.cause = limit a x.cause
  else ∀ j, j < x.active → c j < limit a j

def safe (a : Nat) (c : State) := ∀ j, c j ≤ limit a j

def follows (a : Nat) : State → List Move → Prop
  | _, [] => True
  | c, x :: xs => stepRule a c x ∧ follows a (tick c x) xs

theorem canChoose (a u : Nat) (hc : safe a c) :
    ∃ x, x.active = u ∧ stepRule a c x := by
  by_cases h : ∃ j, j < u ∧ c j = limit a j
  · obtain ⟨j,hj⟩ := h
    exact ⟨⟨u,true,j⟩,rfl,hj⟩
  · refine ⟨⟨u,false,0⟩,rfl,?_⟩
    simp only [stepRule,Bool.false_eq_true,↓reduceIte]
    intro j hj
    have hne : c j ≠ limit a j := fun he => h ⟨j,hj,he⟩
    have := hc j
    omega

theorem preserve {x : Move} (hc : safe a c) (hr : stepRule a c x) :
    safe a (tick c x) := by
  intro j
  by_cases hb : x.reset = true
  · by_cases hv : j < x.active
    · simp [tick,hb,hv]
    · simpa [tick,hv] using hc j
  · simp [stepRule,hb] at hr
    by_cases hv : j < x.active
    · simp [tick,hv,hb]
      have := hr j hv
      omega
    · simpa [tick,hv] using hc j

theorem compatible (hc : safe a c) (h : follows a c xs)
    (closed : ∀ x ∈ xs, x.reset = true → x.active ≤ k) :
    legal a k c xs := by
  induction xs generalizing c with
  | nil => exact fun j _ => hc j
  | cons x xs ih =>
    simp only [follows] at h
    refine ⟨fun j _ => hc j,?_,ih (preserve hc h.1) h.2 ?_⟩
    · intro hr
      have hq := h.1
      simp [stepRule,hr] at hq
      exact ⟨hq.1,closed x (by simp) hr,hq.2⟩
    · exact fun y hy => closed y (by simp [hy])

theorem subtrace (before after : List Move)
    (hc : safe a c) (h : follows a c (before ++ xs ++ after))
    (closed : ∀ x ∈ xs, x.reset = true → x.active ≤ k) :
    ∃ b, legal a k b xs := by
  induction before generalizing c with
  | nil =>
    refine ⟨c,compatible hc ?_ closed⟩
    simp only [List.nil_append] at h
    clear closed
    induction xs generalizing c with
    | nil => trivial
    | cons x xs ih =>
      simp only [List.cons_append,follows] at h
      exact ⟨h.1,ih (preserve hc h.1) h.2⟩
  | cons x zs ih =>
    simp only [List.cons_append,follows] at h
    exact ih (preserve hc h.1) h.2

theorem chargeBound (h : legal a k c xs) (i : Nat) (_hi : i < k) :
    limit a i * charges i xs ≤ xs.length + c i := by
  induction xs generalizing c with
  | nil => simp [charges]
  | cons x xs ih =>
    simp only [legal] at h
    have h' := ih h.2.2
    simp only [charges,List.length_cons,Nat.mul_add]
    split
    next hp =>
      have hx := h.2.1 hp.1
      have hu : i < x.active := by omega
      have hc : c i = limit a i := by rw [← hp.2]; exact hx.2.2
      have he : tick c x i = 0 := by simp [tick,hu,hp.1]
      rw [Nat.mul_one]
      omega
    next =>
      have ht : tick c x i ≤ c i + 1 := by
        unfold tick
        split
        · split <;> omega
        · omega
      rw [Nat.mul_zero]
      omega

theorem endBound (h : legal a k c xs) :
    bad k xs + c k ≤ resets xs + limit a k := by
  induction xs generalizing c with
  | nil =>
    simp only [legal] at h
    simpa [bad,resets] using h k (Nat.le_refl _)
  | cons x xs ih =>
    simp only [legal] at h
    have h' := ih h.2.2
    by_cases hr : x.reset = true
    · have hk := (h.2.1 hr).2.1
      simp [bad,resets,tick,hr,Nat.not_lt.mpr hk] at h' ⊢
      omega
    · by_cases hk : k < x.active
      · simp [bad,resets,tick,hr,hk] at h' ⊢
        omega
      · simp [bad,resets,tick,hr,hk] at h' ⊢
        omega

def total : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n+1, f => f 0 + total n (fun j => f (j+1))

private theorem splitTotal (k : Nat) (f g : Nat → Nat) :
    total k (fun i => f i + g i) = total k f + total k g := by
  induction k generalizing f g with
  | zero => simp [total]
  | succ n ih =>
    simp only [total]
    rw [ih (fun j => f (j+1)) (fun j => g (j+1))]
    omega

private theorem atPoint (k b : Nat) (q : Bool) (hb : q = true → b < k) :
    total k (fun i => if q = true ∧ b=i then 1 else 0) =
      if q then 1 else 0 := by
  induction k generalizing b with
  | zero =>
    have hu : ¬ q = true := by intro h; have := hb h; omega
    simp [total,hu]
  | succ k ih =>
    by_cases hq : q = true
    · cases b with
      | zero =>
        have ht : total k (fun _ => 0) = 0 := by
          clear hb ih
          induction k with
          | zero => rfl
          | succ m step => simp [total,step]
        simp [total,hq,ht]
      | succ b =>
        have h' := ih b (by intro he; have := hb he; omega)
        simpa [total,hq] using h'
    · have h' := ih 0 (by simp [hq])
      simpa [total,hq] using h'

theorem allCharges (h : legal a k c xs) :
    total k (fun i => charges i xs) = resets xs := by
  induction xs generalizing c with
  | nil =>
    exact (atPoint k 0 false (by simp)).trans rfl
  | cons x xs ih =>
    simp only [legal] at h
    simp only [charges,resets]
    rw [splitTotal k (fun i => if x.reset = true ∧ x.cause=i then 1 else 0)
                     (fun i => charges i xs)]
    rw [atPoint k x.cause x.reset (by intro hq; have := h.2.1 hq; omega)]
    rw [ih h.2.2]

private theorem sumCauses (k a n : Nat) (f : Nat → Nat)
    (h : ∀ i, i < k → limit a i * f i ≤ n + limit a i) :
    a * total k f ≤ 2*n + a*k := by
  induction k generalizing a f with
  | zero => simp [total]
  | succ k ih =>
    have hz := h 0 (by omega)
    simp [limit] at hz
    have hs : ∀ i, i < k →
        limit (2*a) i * f (i+1) ≤ n + limit (2*a) i := by
      intro i hi
      have hstep : limit a (i+1) = limit (2*a) i := by
        simp [limit,Nat.pow_succ,Nat.mul_assoc,Nat.mul_comm]
      simpa only [hstep] using h (i+1) (by omega)
    have hv := ih (2*a) (fun i => f (i+1)) hs
    rw [Nat.mul_assoc, Nat.mul_assoc] at hv
    rw [total, Nat.mul_add, Nat.mul_succ]
    omega

theorem classBound (h : legal a k c xs) :
    a * bad k xs ≤ 2*xs.length + (a*a)*2^k + a*k := by
  have hc : ∀ i, i < k → limit a i * charges i xs ≤ xs.length + limit a i := by
    intro i hi
    have start : bounded a k c := by
      cases xs <;> simp [legal] at h
      · exact h
      · exact h.1
    exact Nat.le_trans (chargeBound h i hi)
      (Nat.add_le_add_left (start i (Nat.le_of_lt hi)) _)
  have hr := sumCauses k a xs.length (fun i => charges i xs) hc
  rw [allCharges h] at hr
  have hb : bad k xs ≤ resets xs + limit a k := by
    have := endBound h
    omega
  have hm := Nat.mul_le_mul_left a hb
  rw [Nat.mul_add] at hm
  unfold limit at hm
  rw [← Nat.mul_assoc] at hm
  omega

private theorem indexLe (k : Nat) : k ≤ 2^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ]
    have h : 0 < 2^k := Nat.pow_pos (by decide)
    omega

theorem costClass (h : legal a k c xs) (ha : 1 ≤ a)
    (p loss bill : Nat) (hl : loss ≤ 4*p*bad k xs)
    (hb : p*xs.length ≤ bill) :
    a*loss ≤ 8*bill + 8*(a*a*p*2^k) := by
  have u : a*k ≤ a*a*2^k := by
    have hu : k ≤ a*2^k := Nat.le_trans (indexLe k)
      (by simpa using Nat.mul_le_mul_right (2^k) ha)
    rw [Nat.mul_assoc]
    exact Nat.mul_le_mul_left a hu
  have hc : a*bad k xs ≤ 2*xs.length+2*(a*a*2^k) := by
    have := classBound h
    omega
  have hs := Nat.mul_le_mul_left (4*p) hc
  have h1 : 4*p*(a*bad k xs) = a*(4*p*bad k xs) := by ac_rfl
  have h2 : 4*p*(2*xs.length) = 8*(p*xs.length) := by
    rw [show 8=4*2 from rfl]; ac_rfl
  have h3 : 4*p*(2*(a*a*2^k)) = 8*(a*a*p*2^k) := by
    rw [show 8=4*2 from rfl]; ac_rfl
  rw [Nat.mul_add,h1,h2,h3] at hs
  have ht := Nat.mul_le_mul_left a hl
  omega

private theorem totalHalf {f : Nat → Nat} (n : Nat)
    (h : ∀ i, i+1 < n → 2*f (i+1) = f i) : total n f ≤ 2*f 0 := by
  induction n generalizing f with
  | zero => simp [total]
  | succ k ih =>
    rw [total]
    cases k with
    | zero => simp [total]; omega
    | succ k =>
      have h' := ih (f:=fun i => f (i+1)) (fun i hi => h (i+1) (by omega))
      have h0 := h 0 (by omega)
      simp only [Nat.zero_add] at h' h0
      omega

private theorem totalCost (a n : Nat) (l b f : Nat → Nat)
    (h : ∀ i, i < n → a*l i ≤ 8*b i+8*f i) :
    a * total n l ≤ 8*total n b + 8*total n f := by
  induction n generalizing l b f with
  | zero => simp [total]
  | succ k ih =>
    have hv := ih (fun i => l (i+1)) (fun i => b (i+1)) (fun i => f (i+1))
      (fun i hi => h (i+1) (by omega))
    have hz := h 0 (by omega)
    simp only [total,Nat.mul_add]
    omega

theorem suffixBound (a n : Nat) (ha : 144 ≤ a)
    (words : Nat → List Move) (starts : Nat → State) (p loss bill : Nat → Nat)
    (hs : ∀ k, k < n → legal a k (starts k) (words k))
    (hl : ∀ k, k < n → loss k ≤ 4*p k*bad k (words k))
    (hb : ∀ k, k < n → p k*(words k).length ≤ bill k)
    (hp : ∀ k, k+1 < n → p k = 4*p (k+1))
    (hh : a*a*p 0 ≤ 4*total n bill) :
    2*total n loss ≤ total n bill := by
  let f := fun k => a*a*p k*2^k
  have geo : ∀ k, k+1 < n → 2*f (k+1) = f k := by
    intro k hk
    unfold f
    rw [hp k hk, Nat.pow_succ, show 4=2*2 from rfl]
    ac_rfl
  have ht := totalHalf (f:=f) n geo
  have h0 : f 0 = a*a*p 0 := by simp [f]
  have h : a*total n loss ≤ 8*total n bill+8*total n f :=
    totalCost a n loss bill f (fun k hk =>
      costClass (hs k hk) (by omega) (p k) (loss k) (bill k) (hl k hk) (hb k hk))
  have hg := Nat.mul_le_mul_right (total n loss) ha
  omega

#print axioms canChoose
#print axioms subtrace
#print axioms chargeBound
#print axioms endBound
#print axioms classBound
#print axioms suffixBound

end Erdos64.MabelII.RailCounters
