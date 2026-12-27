import Mathlib.Data.Nat.Find
import Mathlib.Data.Nat.Basic

namespace Vivian268
set_option maxHeartbeats 4000000

inductive Turn where
  | h1 | h2 | h3 | r | a | s | w
  deriving DecidableEq

def Price : Turn → Nat → Prop
  | .h1, n => n=2∨n=6
  | .h2, n => n=3∨n=5
  | .h3, n => n=4
  | .r, n => n=3∨n=4∨n=5∨n=6
  | .a, n => n=2∨n=5∨n=6
  | .s, n => n=4∨n=5
  | .w, n => n=3∨n=4∨n=5

instance (t : Turn) (n : Nat) : Decidable (Price t n) := by
  cases t <;> unfold Price <;> infer_instance

def lo : Turn→Nat
  | .h1 => 2 | .h2 => 3 | .h3 => 4 | .r => 3
  | .a => 2 | .s => 4 | .w => 3

def hi : Turn→Nat
  | .h1 => 6 | .h2 => 5 | .h3 => 4 | .r => 6
  | .a => 6 | .s => 5 | .w => 5

def SumMenu (P Q : Nat→Prop) (x : Nat) : Prop :=
  ∃ p q,P p∧Q q∧x=p+q

def Covers (P : Nat→Prop) (l u : Nat) : Prop :=
  ∀ x,l≤x→x≤u→P x

def GapFour (P : Nat→Prop) (l u : Nat) : Prop :=
  P l ∧ P u ∧ ∀ t,l≤t→t≤u→∃ m,P m∧m≤t∧t≤m+3

theorem menu_gap_four (t : Turn) : GapFour (Price t) (lo t) (hi t) := by
  cases t <;> refine ⟨by simp [Price,lo],by simp [Price,hi],?_⟩ <;> intro x hx hy
  all_goals
    have hc : x=2∨x=3∨x=4∨x=5∨x=6 := by
      simp [lo,hi] at hx hy
      omega
    rcases hc with rfl|rfl|rfl|rfl|rfl
    all_goals first
      | (refine ⟨2,?_,?_,?_⟩ <;> decide)
      | (refine ⟨3,?_,?_,?_⟩ <;> decide)
      | (refine ⟨4,?_,?_,?_⟩ <;> decide)
      | (refine ⟨5,?_,?_,?_⟩ <;> decide)
      | (refine ⟨6,?_,?_,?_⟩ <;> decide)
      | (simp [lo,hi] at hx hy)

theorem turn_hi_ge_lo (t : Turn) : lo t≤hi t := by cases t <;> decide

/-- The neutral interval of width three fills every gap of size at most
four in the next physical menu. This uses actual sums, not a convex hull. -/
theorem add_interval_gap {P Q : Nat→Prop} {l u a b : Nat}
    (hP : Covers P l u) (hw : l+3≤u) (hQ : GapFour Q a b) :
    Covers (SumMenu P Q) (l+a) (u+b) := by
  intro x hl hu
  by_cases h : x-l≤b
  · obtain ⟨m,hm,hmt,htm⟩ := hQ.2.2 (x-l) (by omega) h
    have hmin : l≤x-m := by omega
    have hmax : x-m≤u := by omega
    exact ⟨x-m,m,hP _ hmin hmax,hm,by omega⟩
  · have hmin : l≤x-b := by omega
    have hmax : x-b≤u := by omega
    have hxb : b≤x := by omega
    exact ⟨x-b,b,hP _ hmin hmax,hQ.2.1,by omega⟩

theorem sum_comm (P Q : Nat→Prop) : SumMenu P Q=SumMenu Q P := by
  funext x
  apply propext
  constructor <;> rintro ⟨p,q,hp,hq,hx⟩ <;> exact ⟨q,p,hq,hp,by omega⟩

theorem sum_assoc (P Q R : Nat→Prop) :
    SumMenu (SumMenu P Q) R=SumMenu P (SumMenu Q R) := by
  funext x
  apply propext
  constructor
  · rintro ⟨pq,r,⟨p,q,hp,hq,hpq⟩,hr,hx⟩
    exact ⟨p,q+r,hp,⟨q,r,hq,hr,rfl⟩,by omega⟩
  · rintro ⟨p,qr,hp,⟨q,r,hq,hr,hqr⟩,hx⟩
    exact ⟨p+q,r,⟨p,q,hp,hq,rfl⟩,hr,by omega⟩

def PriceList : List Turn→Nat→Prop
  | [] => fun x=>x=0
  | t::ts => SumMenu (Price t) (PriceList ts)

def loList : List Turn→Nat
  | [] => 0
  | t::ts => lo t+loList ts

def hiList : List Turn→Nat
  | [] => 0
  | t::ts => hi t+hiList ts

lemma list_bounds (ts : List Turn) : loList ts≤hiList ts := by
  induction ts with
  | nil => decide
  | cons t ts ih =>
    have ht := turn_hi_ge_lo t
    simp only [loList,hiList]
    omega

/-- Any filled interval can absorb a list of the seven physical menu types. -/
theorem sum_add_list (P : Nat→Prop) {l u : Nat} (hP : Covers P l u) (hw : l+3≤u)
    (ts : List Turn) :
    Covers (SumMenu P (PriceList ts)) (l+loList ts) (u+hiList ts) := by
  induction ts with
  | nil =>
    intro x hl hu
    have hl' : l≤x := by simpa [loList] using hl
    have hu' : x≤u := by simpa [hiList] using hu
    exact ⟨x,0,hP x hl' hu',rfl,by omega⟩
  | cons t ts ih =>
    have hwidth : l+loList ts+3≤u+hiList ts := by
      have := list_bounds ts
      omega
    have h := add_interval_gap ih hwidth (menu_gap_four t)
    have he : SumMenu P (PriceList (t::ts))=SumMenu (SumMenu P (PriceList ts)) (Price t) := by
      change SumMenu P (SumMenu (Price t) (PriceList ts))=_
      rw [sum_comm (Price t) (PriceList ts),←sum_assoc]
    rw [he]
    intro x hx hy
    apply h
    · simp only [loList] at hx
      omega
    · simp only [hiList] at hy
      omega

theorem r_interval : Covers (Price .r) 3 6 := by
  intro x hx hy
  unfold Price
  omega

/-- Mabel's full interval assertion, even for a lone neutral turn
arbitrarily far from the other turns. -/
theorem neutral_full_interval (ts : List Turn) (hr : Turn.r∈ts) :
    Covers (PriceList ts) (loList ts) (hiList ts) := by
  induction ts with
  | nil => simp at hr
  | cons t ts ih =>
    rw [List.mem_cons] at hr
    rcases hr with rfl|hr
    · exact sum_add_list _ r_interval (by omega) ts
    · have h := ih hr
      have hwidth : loList ts+3≤hiList ts := by
        clear h ih
        induction ts with
        | nil => simp at hr
        | cons t ts ih =>
          rw [List.mem_cons] at hr
          rcases hr with rfl|hr
          · have := list_bounds ts
            simp only [loList,hiList,lo,hi]
            omega
          · have h := ih hr
            have h' := turn_hi_ge_lo t
            simp only [loList,hiList]
            omega
      have h := add_interval_gap h hwidth (menu_gap_four t)
      change Covers (SumMenu (Price t) (PriceList ts)) (lo t+loList ts) (hi t+hiList ts)
      rw [sum_comm]
      intro x hx hy
      exact h x (by omega) (by omega)

/-- Three positive a turns provide every price from 12 to 18. -/
theorem three_a_interval : Covers (PriceList [.a,.a,.a]) 12 18 := by
  intro x hx hy
  have hc : x=12∨x=13∨x=14∨x=15∨x=16∨x=17∨x=18 := by omega
  rcases hc with rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact ⟨2,10,by simp [Price],⟨5,5,by simp [Price],⟨5,0,by simp [Price],rfl,rfl⟩,rfl⟩,rfl⟩
  · exact ⟨2,11,by simp [Price],⟨5,6,by simp [Price],⟨6,0,by simp [Price],rfl,rfl⟩,rfl⟩,rfl⟩
  · exact ⟨2,12,by simp [Price],⟨6,6,by simp [Price],⟨6,0,by simp [Price],rfl,rfl⟩,rfl⟩,rfl⟩
  · exact ⟨5,10,by simp [Price],⟨5,5,by simp [Price],⟨5,0,by simp [Price],rfl,rfl⟩,rfl⟩,rfl⟩
  · exact ⟨5,11,by simp [Price],⟨5,6,by simp [Price],⟨6,0,by simp [Price],rfl,rfl⟩,rfl⟩,rfl⟩
  · exact ⟨5,12,by simp [Price],⟨6,6,by simp [Price],⟨6,0,by simp [Price],rfl,rfl⟩,rfl⟩,rfl⟩
  · exact ⟨6,12,by simp [Price],⟨6,6,by simp [Price],⟨6,0,by simp [Price],rfl,rfl⟩,rfl⟩,rfl⟩

theorem three_a_plus_list (ts : List Turn) :
    Covers (SumMenu (PriceList [.a,.a,.a]) (PriceList ts))
      (12+loList ts) (18+hiList ts) :=
  sum_add_list _ three_a_interval (by omega) ts

/-- Every positive L has a first power of two >=L; for L>=2 the
power is <=2L-2. Proof by the least exponent. -/
theorem dyadic_interval (l u : Nat) (hl : 2≤l) (hu : 2*l-2≤u) :
    ∃ k : Nat, l≤2^k∧2^k≤u := by
  have hbound : ∃ k : Nat,l≤2^k := ⟨l,by
    induction l with
    | zero => simp
    | succ n ih =>
      rw [Nat.pow_succ]
      have hpos : 0<2^n := Nat.pow_pos (by decide)
      omega⟩
  let k := Nat.find hbound
  have hk : l≤2^k := Nat.find_spec hbound
  have hkp : k≠0 := by
    intro h
    rw [h,Nat.pow_zero] at hk
    omega
  obtain ⟨j,hj⟩ := Nat.exists_eq_succ_of_ne_zero hkp
  have hjlt : j<k := by omega
  have hsmall : 2^j<l := by
    by_contra hlarge
    have hle : l≤2^j := by omega
    exact (Nat.not_le_of_lt hjlt) (Nat.find_min' hbound hle)
  refine ⟨k,hk,?_⟩
  rw [hj,Nat.pow_succ]
  omega

theorem filled_neutral_hits (ts : List Turn) (hr : Turn.r∈ts)
    (hl : 4≤loList ts) (hs : 2*loList ts-2≤hiList ts) :
    ∃ k : Nat,4≤2^k∧PriceList ts (2^k) := by
  obtain ⟨k,hlo,hhi⟩ := dyadic_interval (loList ts) (hiList ts) (by omega) hs
  exact ⟨k,by omega,neutral_full_interval ts hr _ hlo hhi⟩

theorem paired_H_slack (n1 n2 : Nat) (h : n2≤n1+2) :
    (n1 : Int)+(n2 : Int)-6 ≤ 2*(2*(n1:Int)-(n2:Int)) := by omega


/-- Repeated ordinary distance-one turns give exactly choices of adding
four; this lemma certifies every requested count of long turns. -/
theorem h1_choices (n j : Nat) (hj : j≤n) :
    PriceList (List.replicate n Turn.h1) (2*n+4*j) := by
  induction n generalizing j with
  | zero =>
    have hj0 : j=0 := by omega
    subst j
    rfl
  | succ n ih =>
    rw [List.replicate_succ]
    change SumMenu (Price .h1) (PriceList (List.replicate n Turn.h1)) _
    by_cases hj0 : j=0
    · subst j
      exact ⟨2,2*n,Or.inl rfl,by simpa using ih 0 (by omega),by omega⟩
    · refine ⟨6,2*n+4*(j-1),Or.inr rfl,ih (j-1) (by omega),?_⟩
      omega

theorem h2_choices (n j : Nat) (hj : j≤n) :
    PriceList (List.replicate n Turn.h2) (3*n+2*j) := by
  induction n generalizing j with
  | zero =>
    have hj0 : j=0 := by omega
    subst j
    rfl
  | succ n ih =>
    rw [List.replicate_succ]
    change SumMenu (Price .h2) (PriceList (List.replicate n Turn.h2)) _
    by_cases hj0 : j=0
    · subst j
      exact ⟨3,3*n,Or.inl rfl,by simpa using ih 0 (by omega),by omega⟩
    · refine ⟨5,3*n+2*(j-1),Or.inr rfl,ih (j-1) (by omega),?_⟩
      omega

/-- One distance-two turn removes the step-four gap in every purely H
menu, leaving a complete parity interval. -/
theorem h_even_choices (n1 n2 j : Nat) (hn2 : 1≤n2) (hj : j≤2*n1+n2) :
    SumMenu (PriceList (List.replicate n1 Turn.h1)) (PriceList (List.replicate n2 Turn.h2))
      (2*n1+3*n2+2*j) := by
  by_cases hi : j/2≤n1
  · let i := j/2
    let r := j-2*i
    have hr : r≤n2 := by dsimp [r,i];omega
    exact ⟨2*n1+4*i,3*n2+2*r,h1_choices n1 i hi,h2_choices n2 r hr,
      by dsimp [r,i];omega⟩
  · let r := j-2*n1
    have hr : r≤n2 := by dsimp [r];omega
    exact ⟨2*n1+4*n1,3*n2+2*r,h1_choices n1 n1 (by omega),h2_choices n2 r hr,by dsimp [r];omega⟩

def ParityCovers (P : Nat→Prop) (l u : Nat) : Prop :=
  ∀ x,l≤x→x≤u→x%2=l%2→P x

theorem h_parity_interval (n1 n2 : Nat) (hn2 : 1≤n2) :
    ParityCovers (SumMenu (PriceList (List.replicate n1 .h1)) (PriceList (List.replicate n2 .h2)))
      (2*n1+3*n2) (6*n1+5*n2) := by
  intro x hx hy hp
  let j := (x-(2*n1+3*n2))/2
  have hj : j≤2*n1+n2 := by dsimp [j];omega
  have he : x=2*n1+3*n2+2*j := by dsimp [j];omega
  rw [he]
  exact h_even_choices n1 n2 j hn2 hj

/-- A mixed normal or abnormal R turn fills the H parity interval
up to three units at either end. In fact the proof does not need the
large H-width hypothesis used in the written argument. -/
theorem mixed_turn_inner {P : Nat→Prop} {l u : Nat}
    (h : ParityCovers P l u) (he : l%2=u%2) (t : Turn)
    (ht : t=.r∨t=.a∨t=.s∨t=.w) :
    Covers (SumMenu P (Price t)) (l+lo t+3) (u+hi t-3) := by
  intro x hx hy
  have hodd_or_even : (x-l)%2=0∨(x-l)%2=1 := by omega
  rcases ht with rfl|rfl|rfl|rfl
  all_goals
    simp only [lo,hi] at hx hy
    rcases hodd_or_even with hEven|hOdd
    all_goals first
      | (refine ⟨x-2,2,h (x-2) (by omega) (by omega) (by omega),by decide,by omega⟩)
      | (refine ⟨x-3,3,h (x-3) (by omega) (by omega) (by omega),by decide,by omega⟩)
      | (refine ⟨x-4,4,h (x-4) (by omega) (by omega) (by omega),by decide,by omega⟩)
      | (refine ⟨x-5,5,h (x-5) (by omega) (by omega) (by omega),by decide,by omega⟩)
      | (refine ⟨x-6,6,h (x-6) (by omega) (by omega) (by omega),by decide,by omega⟩)


/-- The priced H region with one R turn contributes the inner filled
interval. Slack >=7 after adding any other turns guarantees a dyadic. -/
theorem mixed_slack_hit {P : Nat→Prop} {l u : Nat}
    (h : ParityCovers P l u) (he : l%2=u%2) (t : Turn)
    (ht : t=.r∨t=.a∨t=.s∨t=.w)
    (hwidth : l+lo t+6+3≤u+hi t)
    (ts : List Turn)
    (hlo : 4≤l+lo t+loList ts+3)
    (hslack : 2*(l+lo t+loList ts)+7≤u+hi t+hiList ts) :
    ∃ k : Nat,4≤2^k∧SumMenu (SumMenu P (Price t)) (PriceList ts) (2^k) := by
  have hinner := mixed_turn_inner h he t ht
  have hw : l+lo t+3+3≤u+hi t-3 := by omega
  have hfilled := sum_add_list _ hinner hw ts
  obtain ⟨k,hk,hku⟩ := dyadic_interval (l+lo t+3+loList ts)
      (u+hi t-3+hiList ts) (by omega) (by omega)
  exact ⟨k,by omega,hfilled _ hk hku⟩

/-- Three a turns plus any other turns hit when slack is ten. -/
theorem a_slack_hit (ts : List Turn)
    (hs : 2*(6+loList ts)+10≤18+hiList ts) :
    ∃ k : Nat,4≤2^k∧SumMenu (PriceList [.a,.a,.a]) (PriceList ts) (2^k) := by
  obtain ⟨k,hk,hku⟩ := dyadic_interval (12+loList ts) (18+hiList ts) (by omega) (by omega)
  exact ⟨k,by omega,three_a_plus_list ts _ hk hku⟩


/-- The H segment need only have at least five paired/unpaired turns
(with imbalance at most two), giving width >=10 and one distance-two
turn. Any single R turn plus the rest of the menu can use the inner
interval and hit at slack seven. -/
theorem paired_H_mixed_hits (n1 n2 : Nat) (hsize : 5≤n1+n2)
    (hbalance : n1≤n2+2) (t : Turn) (ht : t=.r∨t=.a∨t=.s∨t=.w)
    (ts : List Turn)
    (hslack : 2*(2*n1+3*n2+lo t+loList ts)+7≤6*n1+5*n2+hi t+hiList ts) :
    ∃ k : Nat,4≤2^k∧
      SumMenu (SumMenu
        (SumMenu (PriceList (List.replicate n1 .h1)) (PriceList (List.replicate n2 .h2)))
        (Price t)) (PriceList ts) (2^k) := by
  have hn2 : 1≤n2 := by omega
  have hp := h_parity_interval n1 n2 hn2
  have he : (2*n1+3*n2)%2=(6*n1+5*n2)%2 := by omega
  have hwidth : 2*n1+3*n2+lo t+6+3≤6*n1+5*n2+hi t := by
    have ht' := turn_hi_ge_lo t
    omega
  exact mixed_slack_hit hp he t ht hwidth ts (by omega) hslack

/-- A mixed miss has a stronger triangular box than the 59x12
rectangular search bound. With >=5 H turns the filled inner interval
forces slack <7; with >=3 positive a turns slack <10. -/
theorem sharpened_mixed_box (k a : Nat) (sl : Int)
    (estimate : (k:Int)-30+4*(a:Int)≤2*sl)
    (manyH : 5≤k→sl<7) (manyA : 3≤a→sl<10) :
    k≤43 ∧ a≤12 ∧ (5≤k→k+4*a≤43) ∧ (3≤a→k+4*a≤49) := by omega

end Vivian268
