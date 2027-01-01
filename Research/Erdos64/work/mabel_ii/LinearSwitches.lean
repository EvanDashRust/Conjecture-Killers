import Std

/-! Subset sums of independent switches. Every use consumes one list
position. The arithmetic theorem uses no graph hypotheses. -/
namespace Erdos64.MabelII.LinearSwitches

def hit : List Nat → Nat → Prop
  | [], n => n = 0
  | x::l, n => hit l n ∨ ∃ j, hit l j ∧ n = x+j

def run (l : List Nat) (a h k : Nat) :=
  ∀ i, i ≤ k → hit l (a+h*i)

def supply (l : List Nat) (b k : Nat) :=
  ∃ a h, 1 ≤ h ∧ h ≤ b ∧ run l a h k

theorem perm_hit {l r : List Nat} (p : l.Perm r) :
    ∀ n, hit l n → hit r n := by
  induction p with
  | nil => exact fun _ x => x
  | cons x _ ih =>
    intro n t
    rw [hit] at t ⊢
    rcases t with t | ⟨i,h,g⟩
    · exact .inl (ih _ t)
    · exact .inr ⟨i,ih _ h,g⟩
  | swap x y l =>
    intro n t
    simp only [hit] at t ⊢
    rcases t with (t | ⟨a,ha,e⟩) | ⟨a,(ha|⟨b,hb,f⟩),e⟩
    · exact .inl (.inl t)
    · exact .inr ⟨a,.inl ha,e⟩
    · exact .inl (.inr ⟨a,ha,e⟩)
    · exact .inr ⟨y+b,.inr ⟨b,hb,rfl⟩,by omega⟩
  | trans _ _ ih jh => exact fun n h => jh n (ih n h)

theorem sub_hit {l r : List Nat} (p : l.Sublist r) :
    ∀ n, hit l n → hit r n := by
  induction p with
  | slnil => exact fun _ x => x
  | cons _ _ ih =>
    intro n t
    rw [hit]
    exact .inl (ih n t)
  | cons_cons x _ ih =>
    intro n t
    rw [hit] at t ⊢
    rcases t with t | ⟨i,h,g⟩
    · exact .inl (ih _ t)
    · exact .inr ⟨i,ih _ h,g⟩

theorem lift_supply {l r : List Nat} {b k : Nat}
    (p : ∀ n, hit l n → hit r n) (h : supply l b k) :
    supply r b k := by
  obtain ⟨a,d,hd,w,f⟩ := h
  exact ⟨a,d,hd,w,fun i u => p _ (f i u)⟩

theorem hit_all (l : List Nat) : hit l l.sum := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    rw [hit]
    exact .inr ⟨_,ih,by simp⟩

theorem append_hit {l r : List Nat} {a b : Nat}
    (u : hit l a) (v : hit r b) : hit (l++r) (a+b) := by
  induction l generalizing a with
  | nil => simpa [show a=0 from u] using v
  | cons x l ih =>
    rw [hit] at u
    rw [List.cons_append,hit]
    rcases u with h | ⟨i,h,e⟩
    · exact .inl (ih h)
    · exact .inr ⟨_,ih h,by omega⟩

theorem equal_entries {l : List Nat} {a : Nat} (eq : ∀ x ∈ l, x = a) :
    run l 0 a l.length := by
  intro i hi
  have h : (l.take i).sum = a*i := by
    have hl : l.take i = List.replicate i a := by
      have t := List.eq_replicate_of_mem (l:=l.take i) (a:=a)
        (fun x hx => eq x (List.mem_of_mem_take hx))
      simpa [List.length_take,Nat.min_eq_left hi] using t
    rw [hl]
    simp [Nat.mul_comm]
  rw [Nat.zero_add,← h]
  exact sub_hit (List.take_sublist _ _) _ (hit_all _)

private theorem split_length (l : List Nat) (p : Nat → Bool) :
    (l.filter p).length + (l.filter (fun x => !(p x))).length = l.length := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    cases h : p x <;> simp [h] <;> omega

/- If no two unequal entries differ by at most d then a long list
occupying at most k bins of width d+1 gives the answer directly. -/
theorem bins {d b n : Nat} (hn : 0 < n) (k top : Nat) (l : List Nat)
    (room : k*n < l.length) (size : top ≤ k*(d+1))
    (values : ∀ x ∈ l, 0 < x ∧ x ≤ b ∧ x ≤ top)
    (apart : ∀ x ∈ l, ∀ y ∈ l, x < y → x+d < y) :
    supply l b n := by
  induction k generalizing top l with
  | zero =>
    have h : l ≠ [] := by intro e; simp [e] at room
    obtain ⟨x,hx⟩ := List.exists_mem_of_ne_nil _ h
    have := values x hx
    simp at size
    omega
  | succ k ih =>
    let p := fun x : Nat => decide (k*(d+1)<x)
    have split := split_length l p
    by_cases many : n ≤ (l.filter p).length
    · have h : l.filter p ≠ [] := by intro e; rw [e] at many; simp at many; omega
      obtain ⟨x,hx⟩ := List.exists_mem_of_ne_nil _ h
      obtain ⟨xl,xp⟩ := List.mem_filter.mp hx
      have xv := values x xl
      have eq : ∀ y ∈ l.filter p, y = x := by
        intro y hy
        obtain ⟨yl,yp⟩ := List.mem_filter.mp hy
        have yv := values y yl
        have a := apart x xl y yl
        have c := apart y yl x xl
        simp only [p,decide_eq_true_eq] at xp yp
        rw [Nat.succ_mul] at size
        omega
      exact ⟨0,x,xv.1,xv.2.1,fun i hi =>
        sub_hit List.filter_sublist _ (equal_entries eq i (by omega))⟩
    · have z : ∀ x ∈ l.filter (fun x => !(p x)), 0 < x ∧ x ≤ b ∧ x ≤ k*(d+1) := by
        intro x hx
        obtain ⟨xl,xp⟩ := List.mem_filter.mp hx
        have := values x xl
        simp [p] at xp
        omega
      apply lift_supply (sub_hit (List.filter_sublist (p:=fun x => !(p x))))
      exact ih _ _ (by rw [Nat.succ_mul] at room; omega) (Nat.le_refl _) z
        (fun x hx y hy => apart x (List.mem_filter.mp hx).1 y (List.mem_filter.mp hy).1)

/- Any subset of the differences lifts under one fixed translation,
by taking one member of each disjoint pair. -/
theorem pairs {D d b n : Nat} (hn : 0<n) (bound : D ≤ 4*(d+1))
    (p : Nat) (l : List Nat) (room : 4*n+2*p ≤ l.length)
    (values : ∀ x ∈ l, 0<x ∧ x ≤ b ∧ x ≤ D) :
    supply l b n ∨
    ∃ (ds : List Nat) (a : Nat), ds.length=p ∧
      (∀ x ∈ ds, 0<x ∧ x ≤ d ∧ ∃ y ∈ l, x ≤ y) ∧
      ∀ j, hit ds j → hit l (a+j) := by
  induction p generalizing l with
  | zero =>
    refine .inr ⟨[],0,rfl,by simp,?_⟩
    intro j hj
    rw [hit] at hj
    subst j
    exact sub_hit (List.nil_sublist l) _ (by rfl)
  | succ p ih =>
    by_cases close : ∃ x ∈ l, ∃ y ∈ l, x < y ∧ y ≤ x+d
    · obtain ⟨x,xl,y,yl,xlt,yd⟩ := close
      let r := (l.erase x).erase y
      have pr : l.Perm (x::y::r) :=
        (List.perm_cons_erase xl).trans (List.Perm.cons x
           (List.perm_cons_erase ((List.mem_erase_of_ne (Ne.symm (Nat.ne_of_lt xlt))).mpr yl)))
      have sub : ∀ z ∈ r, z ∈ l := by
        intro z hz
        apply pr.mem_iff.mpr
        simp [hz]
      have len : l.length = r.length+2 := pr.length_eq
      rcases ih r (by omega) (fun z hz => values z (sub z hz)) with ok | ⟨ds,a,ld,g,h⟩
      · exact .inl (lift_supply (perm_hit pr.symm)
          (lift_supply (sub_hit (.cons x (.cons y (.refl r)))) ok))
      · refine .inr ⟨(y-x)::ds,x+a,by simp [ld],?_,?_⟩
        · intro z hz
          rcases List.mem_cons.mp hz with rfl | hz
          · exact ⟨by omega,by omega,y,yl,by omega⟩
          · obtain ⟨pos,low,w,wi,hz⟩ := g z hz
            exact ⟨pos,low,w,sub w wi,hz⟩
        · intro j choice
          apply perm_hit pr.symm
          rw [hit] at choice
          rw [hit,hit]
          rcases choice with no | ⟨i,yes,e⟩
          · exact .inr ⟨a+j,.inl (h j no),by omega⟩
          · exact .inl (.inr ⟨a+i,h i yes,by omega⟩)
    · exact .inl (bins hn 4 D l (by omega) bound values (by
        intro x hx y hy lt
        exact Nat.lt_of_not_le (fun he => close ⟨x,hx,y,hy,lt,he⟩)))

private theorem repeat_residue {h : Nat} (hpos : h>0) (f : Nat → Nat) :
    ∃ i j, i<j ∧ j≤h ∧ f i % h = f j % h := by
  apply Classical.byContradiction
  intro no
  let zs := (List.range (h+1)).map (fun k => f k % h)
  have nd : zs.Nodup := by
    apply List.nodup_iff_pairwise_ne.mpr
    apply List.pairwise_iff_getElem.mpr
    intro i j hi hj lt
    simp [zs] at hi hj ⊢
    exact fun e => no ⟨i,j,lt,by omega,e⟩
  have small : zs ⊆ List.range h := by
    intro x hx
    obtain ⟨k,_,e⟩ := List.mem_map.mp hx
    exact List.mem_range.mpr (e ▸ Nat.mod_lt (f k) hpos)
  have := nd.length_le_of_subset small
  simp [zs] at this
  omega

theorem group {h : Nat} (hpos : h>0) (l : List Nat) (long : h ≤ l.length) :
    ∃ (u r : List Nat) (v : Nat), l.Perm (u++r) ∧ 0 < u.length ∧
        u.length ≤ h ∧ u.sum=h*v := by
  obtain ⟨i,j,lt,hi,matchmod⟩ := repeat_residue hpos (fun a => (l.take a).sum)
  let k := j-i
  have ek : j=i+k := by unfold k; omega
  let u := (l.drop i).take k
  have su : (l.take j).sum=(l.take i).sum+u.sum := by
    conv => lhs; rw [ek,List.take_add,List.sum_append]
  have pos := Nat.mod_add_div (l.take j).sum h
  have neg := Nat.mod_add_div (l.take i).sum h
  let a := (l.take j).sum/h
  let b := (l.take i).sum/h
  have eq : u.sum+h*b=h*a := by unfold a b; omega
  have vv : u.sum=h*(a-b) := by rw [Nat.mul_sub]; omega
  have llen : u.length=k := by
    simp only [u,k,List.length_take,List.length_drop]
    omega
  refine ⟨u,l.take i++l.drop j,a-b,?_,by omega,by omega,vv⟩
  have ident : l=(l.take i++u)++l.drop j := by
    have x : l.take i++u=l.take j := by
      change l.take i++(l.drop i).take k=l.take j
      rw [← List.take_add,← ek]
    rw [x,List.take_append_drop]
  conv => lhs; rw [ident]
  rw [← List.append_assoc]
  exact List.Perm.append_right _ List.perm_append_comm

private theorem sum_bounds {D h : Nat} (l : List Nat)
    (bound : ∀ x ∈ l, h ≤ x ∧ x ≤ D) :
    h*l.length ≤ l.sum ∧ l.sum ≤ D*l.length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have := ih (fun x hx => bound x (by simp [hx]))
    have := bound a (by simp)
    rw [List.length_cons,List.sum_cons,Nat.mul_succ,Nat.mul_succ]
    omega

theorem extend {D a h k : Nat} {l : List Nat}
    (pos : 0<h) (base : run l a h k) (long : D ≤ k) :
    ∀ (n : Nat) (r : List Nat), r.length ≤ n →
      (∀ x ∈ r, h ≤ x ∧ x ≤ D) →
      run (l++r) a h (k+(r.length+1-h)) := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro r rn bound
    by_cases small : r.length < h
    · exact fun i hi => sub_hit (List.sublist_append_left _ _) _ (base i (by omega))
    obtain ⟨u,t,v,pt,pu,uh,su⟩ := group pos r (by omega)
    have eq := pt.length_eq
    rw [List.length_append] at eq
    have bu : ∀ x ∈ u, h ≤ x ∧ x ≤ D :=
      fun x hx => bound x (pt.mem_iff.mpr (List.mem_append.mpr (.inl hx)))
    have bt : ∀ x ∈ t, h ≤ x ∧ x ≤ D :=
      fun x hx => bound x (pt.mem_iff.mpr (List.mem_append.mpr (.inr hx)))
    have small_run := ih t.length (by omega) t (by omega) bt
    have old := sum_bounds u bu
    rw [su] at old
    have vlo := Nat.le_of_mul_le_mul_left old.1 pos
    have vhi : v ≤ D := Nat.le_of_mul_le_mul_left
      (Nat.le_trans old.2 (Nat.le_trans (Nat.mul_le_mul_left D uh) (by rw [Nat.mul_comm]; exact Nat.le_refl _))) pos
    have back : (l++t++u).Perm (l++r) := by
      rw [List.append_assoc]
      exact List.Perm.append_left _ (List.perm_append_comm.trans pt.symm)
    intro i hi
    apply perm_hit back
    by_cases done : i ≤ k+(t.length+1-h)
    · exact sub_hit (List.sublist_append_left _ _) _ (small_run i done)
    · have left := small_run (i-v) (by omega)
      have both := append_hit left (hit_all u)
      rw [su, Nat.mul_sub] at both
      have mono := Nat.mul_le_mul_left h (show v≤i by omega)
      rw [show a+h*i=a+(h*i-h*v)+h*v by omega]
      exact both

theorem bounded_step {D K : Nat} (pos : 0<D) (big : 7≤K) :
    ∀ (b : Nat) (l : List Nat), 10*(K*D) ≤ l.length →
        (∀ x ∈ l, 0<x ∧ x≤b ∧ x≤D) → supply l b (K*D) := by
  induction D using Nat.strongRecOn with
  | ind D ih =>
    intro b l nl values
    have posn := Nat.mul_pos (show 0<K by omega) pos
    let d := D/4
    have bin : D ≤ 4*(d+1) := by unfold d; omega
    by_cases base : d=0
    · exact bins posn 4 D l (by omega) bin values (by intro x hx y hy lt; omega)
    let le := fun x y : Nat => decide (x≤y)
    let sorted := l.mergeSort le
    let xs := sorted.take (9*(K*D))
    let ys := sorted.drop (9*(K*D))
    have sort : sorted.Perm l := List.mergeSort_perm _ _
    have whole : xs ++ ys = sorted := List.take_append_drop _ _
    have path : (xs++ys).Perm l := by rw [whole]; exact sort
    have order : (xs++ys).Pairwise (fun x y => le x y=true) := by
      rw [whole]
      exact List.pairwise_mergeSort
        (by intro i j k; simp only [le,decide_eq_true_eq]; omega)
        (by intro i j; simp [le]; omega) l
    have vx : ∀ x ∈ xs, 0<x ∧ x≤b ∧ x≤D :=
      fun x hx => values x (path.mem_iff.mp (List.mem_append.mpr (.inl hx)))
    have vy : ∀ x ∈ ys, 0<x ∧ x≤b ∧ x≤D :=
      fun x hx => values x (path.mem_iff.mp (List.mem_append.mpr (.inr hx)))
    have xl : xs.length = 9*(K*D) := by
      simp only [xs,List.length_take,sort.length_eq]; omega
    have yl : K*D ≤ ys.length := by
      simp only [ys,List.length_drop,sort.length_eq]; omega
    have sides : 4*(K*d) ≤ K*D := by
      rw [←Nat.mul_assoc,Nat.mul_comm 4 K,Nat.mul_assoc]
      exact Nat.mul_le_mul_left K (by unfold d; omega)
    apply lift_supply (perm_hit path)
    rcases pairs posn bin (10*(K*d)) xs (by omega) vx with ok | ⟨ds,c,nd,good,give⟩
    · exact lift_supply (sub_hit (List.sublist_append_left _ _)) ok
    have nx : xs ≠ [] := by intro e; rw [e] at xl; simp at xl; omega
    let bound := xs.max nx
    have ub : bound ∈ xs := List.max_mem nx
    have lo : ∀ x ∈ ds, 0<x ∧ x≤bound ∧ x≤d := by
      intro x hx
      obtain ⟨hp,hd,y,hy,hxy⟩ := good x hx
      exact ⟨hp,Nat.le_trans hxy (List.le_max_of_mem hy),hd⟩
    obtain ⟨a,h,hp,ht,rec_run⟩ := ih d (by unfold d; omega) (by omega)
      bound ds (by omega) lo
    have bottom : run xs (c+a) h (K*d) := by
      intro i hi
      rw [Nat.add_assoc]
      exact give _ (rec_run i hi)
    obtain ⟨_,hb,hd⟩ := vx bound ub
    have upper : ∀ x ∈ ys, h≤x ∧ x≤D := by
      intro x hx
      have ge := (List.pairwise_append.mp order).2.2 bound ub x hx
      simp only [le,decide_eq_true_eq] at ge
      exact ⟨by omega,(vy x hx).2.2⟩
    have kd : D ≤ K*d := by
      have := Nat.mul_le_mul_right d big
      unfold d at *
      omega
    exact ⟨c+a,h,hp,by omega,fun i hi =>
      extend hp bottom kd ys.length ys (by omega) upper i (by omega)⟩

theorem linear {D K : Nat} (pos : 0<D) (big : 7≤K) (l : List Nat)
    (len : 10*(K*D) ≤ l.length) (cost : ∀ x ∈ l, 0<x ∧ x ≤ D) :
    supply l D (K*D) :=
  bounded_step pos big D l len (fun x hx => ⟨(cost x hx).1,(cost x hx).2,(cost x hx).2⟩)

#print axioms pairs
#print axioms group
#print axioms extend
#print axioms bounded_step
#print axioms linear

/- An online oracle may depend on every earlier support choice.
The newest entry of an accepted list is at its head. -/
def divisor : List Nat → Nat
  | [] => 0
  | x::xs => Nat.gcd x (divisor xs)

def oracle (good : List Nat → Prop) (D H : Nat) :=
  good [] ∧ ∀ xs, good xs → xs.length < 71*D →
    ∃ os : List Nat, os ≠ [] ∧ divisor os ∣ H ∧
      ∀ c ∈ os, 0<c ∧ c ≤ D ∧ good (c::xs)

def closed (P : Nat → Prop) (d : Nat) :=
  ∀ x, P x → P (x+d)

def period (P : Nat → Prop) (b : Nat) :=
  ∀ x y, x%b = y%b → P x → P y

theorem closed_mul {P : Nat → Prop} {d : Nat} (step : closed P d) (k : Nat) :
    closed P (d*k) := by
  induction k with
  | zero => simp [closed]
  | succ k ih =>
    intro x hx
    rw [Nat.mul_succ,← Nat.add_assoc]
    exact step _ (ih _ hx)

theorem closed_sub {P : Nat → Prop} {b d c : Nat} (pb : 0<b) (rep : period P b)
    (cd : c≤d) (a : closed P d) (w : closed P c) : closed P (d-c) := by
  intro x hx
  have q := closed_mul w (b-1) _ (a x hx)
  have one : c*(b-1)+c=c*b := by
    rw [←Nat.mul_succ, show (b-1).succ=b by omega]
  apply rep _ _ _ q
  rw [show x+d+c*(b-1) = x+(d-c)+c*b by omega]
  exact Nat.add_mul_mod_self_right _ _ _

theorem closed_gcd {P : Nat → Prop} {b : Nat} (pb : 0<b) (rep : period P b)
    (a d : Nat) : closed P a → closed P d → closed P (Nat.gcd a d) := by
  induction a,d using Nat.gcd.induction with
  | H0 n => simp
  | H1 u v _ ih =>
    intro cu cv
    rw [Nat.gcd_rec]
    have em := Nat.mod_add_div v u
    have red : closed P (v-u*(v/u)) :=
      closed_sub pb rep (by omega) cv (closed_mul cu (v/u))
    rw [←show v%u = v-u*(v/u) by omega] at red
    exact ih red cu

theorem closed_list {P : Nat → Prop} {b : Nat} (pb : 0<b) (rep : period P b)
    (os : List Nat) (all : ∀ c ∈ os, closed P c) : closed P (divisor os) := by
  induction os with
  | nil => simp [divisor,closed]
  | cons c os ih =>
    exact closed_gcd pb rep c _ (all c (by simp))
      (ih (fun d hd => all d (by simp [hd])))

def res (b : Nat) (l : List Nat) (r : Nat) :=
  ∃ x, hit l x ∧ x%b=r%b

theorem res_period (b : Nat) (l : List Nat) : period (res b l) b := by
  rintro x y e ⟨v,t,u⟩
  exact ⟨v,t,u.trans e⟩

theorem next_res {b H : Nat} (pos : 0<b) (xs os : List Nat) (div : divisor os ∣ H)
    (miss : ¬closed (res b xs) H) :
    ∃ c ∈ os, ∃ r, r<b ∧ res b (c::xs) r ∧ ¬res b xs r := by
  apply Classical.byContradiction
  intro no
  apply miss
  obtain ⟨k,eq⟩ := div
  rw [eq]
  apply closed_mul
  apply closed_list pos (res_period b xs)
  rintro c hc u ⟨v,t,e⟩
  have here : res b (c::xs) ((u+c)%b) := by
    refine ⟨c+v,?_,?_⟩
    · rw [hit]
      exact .inr ⟨v,t,rfl⟩
    · rw [Nat.mod_mod,Nat.add_comm c,←Nat.mod_add_mod,←Nat.mod_add_mod u,e]
  have old : res b xs ((u+c)%b) :=
    Classical.byContradiction (fun missing => no ⟨c,hc,_,Nat.mod_lt _ pos,here,missing⟩)
  exact res_period b xs _ _ (Nat.mod_mod _ _) old

theorem fresh {good : List Nat → Prop} {D H : Nat} (ok : oracle good D H)
    (n : Nat) (small : n ≤ 71*D) :
    ∃ l, good l ∧ l.length=n ∧ ∀ c ∈ l, 0<c ∧ c ≤ D := by
  induction n with
  | zero => exact ⟨[],ok.1,rfl,by simp⟩
  | succ n ih =>
    obtain ⟨l,g,e,m⟩ := ih (by omega)
    obtain ⟨os,ne,_,all⟩ := ok.2 l g (by omega)
    obtain ⟨c,hc⟩ := List.exists_mem_of_ne_nil os ne
    obtain ⟨pc,dc,nc⟩ := all c hc
    refine ⟨c::l,nc,by simp [e],?_⟩
    intro d hd
    rcases List.mem_cons.mp hd with rfl | more
    · exact ⟨pc,dc⟩
    · exact m d more

theorem finish_res {good : List Nat → Prop} {D H b : Nat}
    (ok : oracle good D H) (base : List Nat) (len : base.length = 70*D)
    (pb : 0<b) (top : b ≤ D) :
    ∀ (n : Nat) (l seen : List Nat), b-seen.length ≤ n →
       good (l++base) → seen.Nodup →
       (∀ a ∈ seen, a<b ∧ res b l a) →
       seen.length=l.length+1 →
       (∀ x ∈ l, x ≤ D) →
       ∃ r : List Nat, r.length<b ∧ good (r++base) ∧
           (∀ x ∈ r, x ≤ D) ∧ closed (res b r) H := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro l seen fuel guard nd bound sz small
    have many : seen.length ≤ b := by
      have incl : seen ⊆ List.range b :=
        fun a ha => List.mem_range.mpr (bound a ha).1
      simpa using nd.length_le_of_subset incl
    by_cases done : closed (res b l) H
    · exact ⟨l,by omega,guard,small,done⟩
    have cur : (l++base).length < 71*D := by rw [List.length_append]; omega
    obtain ⟨os,_,div,all⟩ := ok.2 (l++base) guard cur
    obtain ⟨c,hc,u,ub,new,absent⟩ := next_res pb l os div done
    obtain ⟨_,cap,step⟩ := all c hc
    have unseen : u ∉ seen := fun hu => absent (bound u hu).2
    have nod : (u::seen).Nodup := List.nodup_cons.mpr ⟨unseen,nd⟩
    have valid : ∀ i ∈ u::seen, i<b ∧ res b (c::l) i := by
      intro i hi
      rcases List.mem_cons.mp hi with eq | old
      · subst i
        exact ⟨ub,new⟩
      · obtain ⟨lt,v,hitv,e⟩ := bound i old
        exact ⟨lt,v,by rw [hit]; exact .inl hitv,e⟩
    have more : (u::seen).length ≤ b := by
      have incl : (u::seen) ⊆ List.range b :=
        fun a ha => List.mem_range.mpr (valid a ha).1
      simpa using nod.length_le_of_subset incl
    rw [List.length_cons] at more
    apply ih (b-(u::seen).length) (by simp; omega) (c::l) (u::seen)
      (Nat.le_refl _) step nod valid (by simp [sz])
    intro x hx
    rcases List.mem_cons.mp hx with rfl | hx
    · exact cap
    · exact small x hx

private theorem hit_le {l : List Nat} {v D : Nat} (hitv : hit l v)
    (small : ∀ x ∈ l, x ≤ D) : v ≤ D*l.length := by
  induction l generalizing v with
  | nil => rw [hit] at hitv; omega
  | cons a l ih =>
    rw [hit] at hitv
    have lo := small a (by simp)
    have h : ∀ x ∈ l, x ≤ D := fun x hx => small x (by simp [hx])
    rw [List.length_cons,Nat.mul_succ]
    rcases hitv with t | ⟨u,t,eq⟩
    · have := ih t h
      omega
    · have := ih t h
      omega

theorem fill {D H h a : Nat} {r base : List Nat}
    (pos : 0<h) (low : 0<H) (step : H ≤ D)
    (long : run base a h (7*D))
    (size : r.length<h) (cap : ∀ x ∈ r, x ≤ D)
    (residues : closed (res h r) H) :
    ∃ c, ∀ j, H*j ≤ 5*D → hit (r++base) (c+H*j) := by
  let b := (h*D)/H + 1
  have both : h*D ≤ H*b ∧ H*b ≤ h*D+H := by
    have := Nat.div_add_mod (h*D) H
    have := Nat.mod_lt (h*D) low
    unfold b
    rw [Nat.mul_succ]
    omega
  refine ⟨a+H*b,?_⟩
  intro j budget
  let goal := H*(b+j)
  have hd : D ≤ h*D := by
    simpa using Nat.mul_le_mul_right D (show 1 ≤ h by omega)
  have gd : h*D ≤ goal ∧ goal ≤ h*(7*D) := by
    unfold goal
    rw [Nat.mul_add,Nat.mul_left_comm h 7 D]
    omega
  have zero : res h r 0 := ⟨0,sub_hit (List.nil_sublist r) _ (by rfl),rfl⟩
  have atGoal : res h r goal := by
    simpa [goal] using closed_mul residues (b+j) 0 zero
  obtain ⟨x,xr,eq⟩ := atGoal
  have xg : x ≤ goal := Nat.le_trans (hit_le xr cap)
    (Nat.le_trans (Nat.mul_le_mul_left D (Nat.le_of_lt size))
      (by rw [Nat.mul_comm]; exact gd.1))
  have exactHit : x+h*(goal/h-x/h)=goal := by
    have := Nat.div_add_mod x h
    have := Nat.div_add_mod goal h
    rw [Nat.mul_sub]
    omega
  have amount : goal/h-x/h ≤ 7*D :=
    Nat.le_of_mul_le_mul_left (by omega) pos
  have got := append_hit xr (long _ amount)
  have final : a+H*b+H*j=x+(a+h*(goal/h-x/h)) := by
    have : goal=H*b+H*j := Nat.mul_add H b j
    omega
  rw [final]
  exact got

theorem online {D H : Nat} {good : List Nat → Prop}
    (ok : oracle good D H) (pos : 0<H) (le : H≤D) :
    ∃ l : List Nat, l.length < 71*D ∧ good l ∧
        ∃ a, ∀ i, H*i≤5*D → hit l (a+H*i) := by
  obtain ⟨base,yes,n,cost⟩ := fresh ok (70*D) (by omega)
  obtain ⟨a,h,hp,ht,ap⟩ := linear (D:=D) (K:=7) (by omega)
    (by omega) base (by omega) cost
  have empty : ∀ x ∈ [0], x<h ∧ res h [] x := by
    intro x hx
    simp at hx
    subst x
    exact ⟨hp,0,by rfl,rfl⟩
  obtain ⟨r,rs,gs,lo,last⟩ := finish_res ok base n hp ht h [] [0]
    (by simp) yes (by simp) empty rfl (by simp)
  exact ⟨r++base,by rw [List.length_append]; omega,gs,
    fill hp pos le ap rs lo last⟩

#print axioms next_res
#print axioms finish_res
#print axioms fill
#print axioms online

end Erdos64.MabelII.LinearSwitches
