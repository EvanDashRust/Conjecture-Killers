import Std

/-!
The sharp bound on the number of different minimum cuts of odd size
supported on a given list of edges. Edges are a list of ordered pairs.
Cuts are distinguished by the partitions, up to complementation.
No cycle-selection result is assumed here.
-/

namespace Erdos64.MabelII.OddCuts
universe u

abbrev Side (V : Type u) := V → Bool
abbrev Edge (V : Type u) := V × V

variable {V : Type u}
noncomputable section
open Classical

def bit (p : Prop) : Nat := if p then 1 else 0

def cost {X : Type u} (L : List X) (f : X → Prop) : Nat :=
  (L.map (fun x => bit (f x))).sum

theorem cost_nil {X : Type u} (f : X → Prop) : cost [] f = 0 := by
  simp [cost]

theorem cost_cons {X : Type u} (x : X) (L : List X) (f : X → Prop) :
    cost (x::L) f = bit (f x) + cost L f := by simp [cost]

theorem cost_le {X : Type u} (L : List X) (f g : X → Prop)
    (h : ∀ x, f x → g x) : cost L f ≤ cost L g := by
  induction L with
  | nil => simp [cost]
  | cons x xs ih =>
    rw [cost_cons,cost_cons]
    refine Nat.add_le_add ?_ ih
    by_cases hx : f x
    · simp [bit,hx,h x hx]
    · simp [bit,hx]

def hit (a : Side V) (e : Edge V) := a e.1 ≠ a e.2
def boundary (G : List (Edge V)) (a : Side V) := cost G (hit a)
def active (A : List (Side V)) (e : Edge V) := ∃ a ∈ A, hit a e
def bill (G : List (Edge V)) (A : List (Side V)) := cost G (active A)

def lower (d : Nat) (G : List (Edge V)) :=
  ∀ a, (∃ e, hit a e) → d ≤ boundary G a

def distinct (a b : Side V) := ∃ e, (hit a e ∧ ¬ hit b e) ∨ (hit b e ∧ ¬ hit a e)

def valid (G : List (Edge V)) (d : Nat) (A : List (Side V)) :=
  A.Nodup ∧ (∀ a ∈ A, boundary G a = d) ∧
  ∀ a ∈ A, ∀ b ∈ A, a ≠ b → distinct a b

def corner (a b : Side V) (i j : Bool) : Side V :=
  fun x => decide (a x = i ∧ b x = j)

def flip (a : Side V) : Side V := fun x => !(a x)

def between (a b : Side V) (e : Edge V) :=
  (a e.1 = true ∧ b e.2 = true) ∨ (b e.1 = true ∧ a e.2 = true)

def constantAt (a : Side V) (i : Bool) (b : Side V) :=
  ∀ x y, a x = i → a y = i → b x = b y

private theorem uncross (G : List (Edge V)) (a b : Side V) :
    boundary G (corner a b true true) + boundary G (corner a b false false) ≤
      boundary G a + boundary G b := by
  unfold boundary
  induction G with
  | nil => simp [cost]
  | cons e G ih =>
    simp only [cost_cons]
    have t : bit (hit (corner a b true true) e) + bit (hit (corner a b false false) e)
          ≤ bit (hit a e) + bit (hit b e) := by
      cases ha : a e.1 <;> cases hb : a e.2 <;>
        cases hc : b e.1 <;> cases hd : b e.2 <;>
        simp [hit,corner,ha,hb,hc,hd,bit]
    omega

private theorem parity (G : List (Edge V)) (a b : Side V) :
    boundary G (corner a b true true) + boundary G (corner a b true false) =
      boundary G a + 2 * cost G (between (corner a b true true) (corner a b true false)) := by
  unfold boundary
  induction G with
  | nil => simp [cost]
  | cons e G ih =>
    simp only [cost_cons]
    have t : bit (hit (corner a b true true) e) + bit (hit (corner a b true false) e) =
         bit (hit a e) + 2 * bit (between (corner a b true true) (corner a b true false) e) := by
      cases ha : a e.1 <;> cases hb : a e.2 <;>
        cases hc : b e.1 <;> cases hd : b e.2 <;>
        simp [hit,corner,between,ha,hb,hc,hd,bit]
    omega

private theorem flipSize (G : List (Edge V)) (b : Side V) :
    boundary G (flip b) = boundary G b := by
  simp [boundary,cost,hit,flip]

theorem compatible {G : List (Edge V)} {a b : Side V} {d : Nat}
    (odd : d%2=1) (lo : lower d G) (ha : boundary G a=d) (hb : boundary G b=d) :
    constantAt a true b ∨ constantAt a false b := by
  apply Classical.byContradiction
  intro h
  have corners (i j : Bool) : ∃ x, a x=i ∧ b x=j := by
    apply Classical.byContradiction
    intro no
    have k : constantAt a i b := by
      intro x y ax ay
      have hx : b x ≠ j := fun e => no ⟨x,ax,e⟩
      have hy : b y ≠ j := fun e => no ⟨y,ay,e⟩
      cases h1 : b x <;> cases h2 : b y <;> cases j <;> simp [h1,h2] at hx hy ⊢
    cases i
    · exact h (.inr k)
    · exact h (.inl k)
  have bound (i j : Bool) : d ≤ boundary G (corner a b i j) := by
    obtain ⟨x,hx,bx⟩ := corners i j
    obtain ⟨y,hy,_⟩ := corners (!i) j
    exact lo _ ⟨(x,y),by simp [hit,corner,hx,bx,hy]⟩
  have u := uncross G a b
  have v := uncross G a (flip b)
  have eq (i j : Bool) : corner a (flip b) i j = corner a b i (!j) := by
    funext x
    cases j <;> simp [corner,flip]
  rw [eq,eq,flipSize] at v
  have z := parity G a b
  have b1 := bound true true
  have b2 := bound true false
  have b3 := bound false true
  have b4 := bound false false
  simp only [Bool.not_false,Bool.not_true] at v
  omega

-- With no splitting cut, an edge can cross at most two members.
def splitAt (A : List (Side V)) (a : Side V) :=
    (∃ b ∈ A, ¬ constantAt a true b ∧ b ≠ a) ∧
    (∃ b ∈ A, ¬ constantAt a false b ∧ b ≠ a)

def quiet (A : List (Side V)) (a : Side V) (i : Bool) :=
  ∀ b ∈ A, b ≠ a → constantAt a i b

private theorem endpoint {A : List (Side V)} (a : Side V) (e : Edge V)
    (h : ¬splitAt A a) (he : hit a e) :
    quiet A a (a e.1) ∨ quiet A a (a e.2) := by
  have hq : quiet A a true ∨ quiet A a false := by
    apply Classical.byContradiction
    intro hc
    simp only [quiet,not_or,not_forall] at hc
    apply h
    obtain ⟨⟨x,hx,xne,h1⟩,⟨y,hy,yne,h2⟩⟩ := hc
    exact ⟨⟨x,hx,h1,xne⟩,⟨y,hy,h2,yne⟩⟩
  unfold hit at he
  cases ha : a e.1 <;> cases hb : a e.2 <;>
    simp [ha,hb] at he ⊢
  · exact hq.symm
  · exact hq

private theorem exclusive {A : List (Side V)} {a b : Side V}
    (ha : a ∈ A) (hb : b ∈ A) (ne : a ≠ b) (ds : distinct a b)
    (x : V) (qa : quiet A a (a x)) (qb : quiet A b (b x)) : False := by
  have agrees (y : V) : a y = a x ↔ b y = b x :=
    ⟨fun t => qa b hb (Ne.symm ne) y x t rfl, fun t => qb a ha ne y x t rfl⟩
  obtain ⟨e,h⟩ := ds
  have u := agrees e.1
  have v := agrees e.2
  unfold hit at h
  have eq : ∀ r s t w u v : Bool,
      (r = u ↔ t = v) → (s = u ↔ w = v) → ((r ≠ s ∧ ¬t ≠ w) ∨ (t ≠ w ∧ ¬r ≠ s)) → False := by decide
  exact eq _ _ _ _ _ _ u v h

private theorem feeFilter {X : Type u} (A : List X) (f : X → Prop) :
    cost A f = (A.filter (fun x => decide (f x))).length := by
  induction A with
  | nil => simp [cost]
  | cons x xs ih =>
    by_cases hx : f x <;> simp [cost_cons,hx,bit,ih,Nat.add_comm]

private theorem atMostTwo {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (v : valid G d A) (ns : ∀ a ∈ A, ¬ splitAt A a) (e : Edge V) :
    cost A (fun a => hit a e) ≤ 2 * bit (active A e) := by
  rw [feeFilter]
  generalize H : A.filter (fun a => decide (hit a e)) = L
  have inc (a) (ha : a ∈ L) : a ∈ A ∧ hit a e := by
    rw [← H] at ha
    simpa using ha
  have nd : L.Nodup := by
    rw [← H]
    exact v.1.sublist List.filter_sublist
  cases L with
  | nil => simp
  | cons a l =>
    obtain ⟨ha,ea⟩ := inc a (by simp)
    have act : active A e := ⟨a,ha,ea⟩
    simp only [bit,act,↓reduceIte,List.length_cons]
    cases l with
    | nil => simp
    | cons b l =>
      cases l with
      | nil => simp
      | cons c l =>
        obtain ⟨hb,eb⟩ := inc b (by simp)
        obtain ⟨hc,ec⟩ := inc c (by simp)
        simp only [List.nodup_cons,List.mem_cons,not_or] at nd
        have ab := nd.1.1
        have ac := nd.1.2.1
        have bc := nd.2.1.1
        have noab := exclusive ha hb ab (v.2.2 a ha b hb ab)
        have noac := exclusive ha hc ac (v.2.2 a ha c hc ac)
        have nobc := exclusive hb hc bc (v.2.2 b hb c hc bc)
        rcases endpoint a e (ns a ha) ea with qa|qa <;>
          rcases endpoint b e (ns b hb) eb with qb|qb <;>
          rcases endpoint c e (ns c hc) ec with qc|qc
        all_goals first | exact False.elim (noab _ qa qb)
                        | exact False.elim (noac _ qa qc)
                        | exact False.elim (nobc _ qb qc)

def sumSide (A : List (Side V)) : Side V :=
  fun x => decide (cost A (fun a => a x = true) % 2 = 1)

private theorem xorBit (A : List (Side V)) (e : Edge V) :
    bit (hit (sumSide A) e) = cost A (fun a => hit a e) % 2 := by
  have eq : (cost A (fun a => a e.1 = true) + cost A (fun a => a e.2 = true)) % 2 =
      cost A (fun a => hit a e) % 2 := by
    induction A with
    | nil => simp [cost]
    | cons a l ih =>
      simp only [cost_cons]
      have hv : bit (hit a e) % 2 =
           (bit (a e.1 = true)+bit (a e.2 = true)) % 2 := by
        cases h1 : a e.1 <;> cases h2 : a e.2 <;> simp [hit,h1,h2,bit]
      omega
  unfold hit at eq
  unfold hit sumSide bit
  split <;> rename_i h <;> simp at h <;> omega

def load (G : List (Edge V)) (A : List (Side V)) : Nat :=
  (A.map (fun a => boundary G a)).sum

private theorem load_eq {G : List (Edge V)} {A : List (Side V)} {d : Nat}
    (all : ∀ a ∈ A, boundary G a = d) :
    load G A = A.length*d := by
  induction A with
  | nil => simp [load]
  | cons a l ih =>
    have h := ih (fun b hb => all b (List.mem_cons_of_mem a hb))
    have ha := all a (by simp)
    simp only [load] at *
    simp [ha,h,Nat.add_mul,Nat.add_comm]

private theorem load_cons (G : List (Edge V)) (A : List (Side V)) (e : Edge V) :
    load (e::G) A = cost A (fun a => hit a e) + load G A := by
  induction A with
  | nil => simp [load,cost]
  | cons a l ih =>
    simp only [load,List.map_cons,List.sum_cons,boundary,cost_cons] at *
    omega

private theorem load_noSplit (G : List (Edge V)) (A : List (Side V))
    (h : ∀ e, cost A (fun a => hit a e) ≤ 2 * bit (active A e)) :
    load G A + boundary G (sumSide A) = 2 * bill G A := by
  induction G with
  | nil =>
    have v := load_eq (G:=[]) (A:=A) (d:=0) (by simp [boundary,cost])
    simp [v,boundary,bill,cost]
  | cons e t ih =>
    rw [load_cons]
    unfold boundary bill at *
    rw [cost_cons,cost_cons,xorBit]
    have z := h e
    by_cases act : active A e
    · have pos : 0 < cost A (fun a => hit a e) := by
        obtain ⟨a,ha,he⟩ := act
        rw [feeFilter]
        have mem : a ∈ A.filter (fun a => decide (hit a e)) := by simp [ha,he]
        exact List.length_pos_of_mem mem
      simp [bit,act] at z ⊢
      omega
    · simp [bit,act] at z ⊢
      omega

private theorem nonemptyHit (G : List (Edge V)) (a : Side V)
    (pos : 0 < boundary G a) : ∃ e, hit a e := by
  unfold boundary at pos
  rw [feeFilter] at pos
  obtain ⟨e,h⟩ := List.exists_mem_of_length_pos pos
  exact ⟨e, by simpa using (List.mem_filter.mp h).2⟩

private theorem small_extra {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (v : valid G d A) (lo : lower d G) (two : A.length=2) :
    d ≤ boundary G (sumSide A) := by
  obtain ⟨a,b,eql⟩ : ∃ a b, A = [a,b] := by
    cases A with
    | nil => simp at two
    | cons a l =>
      cases l with
      | nil => simp at two
      | cons b r =>
        have : r=[] := by simpa using two
        exact ⟨a,b, by simp [this]⟩
  subst A
  have ab : a≠b := by simpa using v.1
  obtain ⟨e,h⟩ := v.2.2 a (by simp) b (by simp) ab
  refine lo _ ⟨e,?_⟩
  have w := xorBit [a,b] e
  rcases h with ⟨u,v'⟩ | ⟨u,v'⟩ <;>
    simp [cost_cons,cost_nil,bit,u,v'] at w <;> exact w

-- An atom of the compatible split system or a sum of such atoms.
def rate (d s b : Nat) := ∃ q, 0<q ∧ q*d ≤ s ∧
    (b+2 ≤ 3*q ∨ (b+2 ≤ 3*q+1 ∧ 2*(q*d)+d < 2*s))

theorem atom {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (odd : d%2=1) (lo : lower d G) (v : valid G d A)
    (pos : 0<A.length) (ns : ∀ a ∈ A, ¬splitAt A a) :
    rate d (bill G A) A.length := by
  have loadEq := load_noSplit G A (atMostTwo v ns)
  rw [load_eq v.2.1] at loadEq
  by_cases two : A.length=2
  · have h := small_extra v lo two
    rw [two,Nat.two_mul] at loadEq
    refine ⟨1,by decide,?_,.inr ⟨by omega,?_⟩⟩ <;>
      simp only [Nat.one_mul] <;> omega
  let l := A.length/2
  by_cases even : A.length = l+l
  · rw [even,Nat.add_mul] at loadEq
    exact ⟨l,by omega,by omega,.inl (by omega)⟩
  · have code : A.length = l+l+1 := by unfold l at *; omega
    rw [code,Nat.add_mul,Nat.add_mul,Nat.one_mul] at loadEq
    have u : 0 < boundary G (sumSide A) := by omega
    have h := lo _ (nonemptyHit G _ u)
    refine ⟨l+1,by omega,?_,.inl (by omega)⟩
    rw [Nat.add_mul,Nat.one_mul]
    omega

theorem addRate {d s s₁ s₂ b b₁ b₂ : Nat}
    (h1 : rate d s₁ b₁) (h2 : rate d s₂ b₂)
    (hs : s₁+s₂=s+d) (hb : b₁+b₂=b+1) : rate d s b := by
  obtain ⟨p,hp,pay1,a⟩ := h1
  obtain ⟨q,hq,pay2,c⟩ := h2
  have dec : (p+q-1)*d+d=p*d+q*d := by
    rw [← Nat.succ_mul,show (p+q-1).succ = p+q by omega,Nat.add_mul]
  by_cases gain : 2*(p*d)+d<2*s₁ ∧ 2*(q*d)+d<2*s₂
  · refine ⟨p+q,by omega,?_,.inl (by omega)⟩
    rw [Nat.add_mul]
    omega
  · refine ⟨p+q-1,by omega,by omega,?_⟩
    omega

theorem rateBound {d s b q r : Nat} (h : rate d s b) (_hd : 0<d)
    (small : r<d) (budget : s≤q*d+r) :
    b+2 ≤ 3*q + (if d<2*r then 1 else 0) := by
  obtain ⟨j,_,pay,quota⟩ := h
  have jle : j ≤ q := by
    by_cases hz : j ≤ q
    · exact hz
    · have z := Nat.mul_le_mul_right d (show q+1≤j by omega)
      rw [Nat.add_mul,Nat.one_mul] at z
      omega
  by_cases e : j = q
  · subst j
    split <;> omega
  · split <;> omega

def keep (a : Side V) (i : Bool) (b : Side V) :=
   b=a ∨ ¬constantAt a i b

def half (A : List (Side V)) (a : Side V) (i : Bool) :=
   A.filter (fun b => decide (keep a i b))

private theorem member (A : List (Side V)) (a b : Side V) (i : Bool) :
    b ∈ half A a i ↔ b ∈ A ∧ keep a i b := by
  simp [half]

private theorem cover {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (odd : d%2=1) (validA : valid G d A) {a b : Side V} (ha : a ∈ A) (hb : b ∈ A) :
    keep a true b ∨ keep a false b := by
  by_cases ab : b=a
  · exact .inl (.inl ab)
  apply Classical.byContradiction
  intro h
  simp only [keep,not_or,not_not] at h
  obtain ⟨e,ds⟩ := validA.2.2 b hb a ha ab
  have consts (i : Bool) : constantAt a i b := by
    cases i
    · exact h.2.2
    · exact h.1.2
  have pos : 0 < boundary G b := by
    rw [validA.2.1 b hb]
    omega
  obtain ⟨w,bw⟩ := nonemptyHit G _ pos
  have bw' : a w.1 ≠ a w.2 := by
    intro eq
    exact bw (consts (a w.1) _ _ rfl eq.symm)
  have f (x : V) : b x = if a x = a w.1 then b w.1 else b w.2 := by
    split
    · exact consts (a w.1) _ _ (by assumption) rfl
    · exact consts (a w.2) _ _ (by
        have bv : ∀ u v t : Bool, u≠v → t≠u → t=v := by decide
        exact bv _ _ _ bw' (by assumption)) rfl
  unfold hit at ds bw
  rw [f e.1,f e.2] at ds
  have q : ∀ u v t c f : Bool, c≠f →
      let r := if u=t then c else f
      let s := if v=t then c else f
      ((r≠s ∧ ¬u≠v) ∨ (u≠v ∧ ¬r≠s)) → False := by decide
  exact q _ _ _ _ _ bw ds

private theorem opposite {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (odd : d%2=1) (lo : lower d G) (v : valid G d A)
    {a b : Side V} {i : Bool} (ha : a ∈ A) (hb : b ∈ A) (k : keep a i b) :
    constantAt a (!i) b := by
  rcases k with rfl|k
  · exact fun _ _ u w => u.trans w.symm
  have h := compatible odd lo (v.2.1 a ha) (v.2.1 b hb)
  cases i
  · exact h.resolve_right k
  · exact h.resolve_left k

private theorem valid_half {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (v : valid G d A) (a : Side V) (i : Bool) : valid G d (half A a i) := by
  exact ⟨v.1.sublist List.filter_sublist,
    fun b hb => v.2.1 b ((member A a b i).mp hb).1,
    fun b hb c hc => v.2.2 b ((member A a b i).mp hb).1 c ((member A a c i).mp hc).1⟩

private theorem measure_split {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (odd : d%2=1) (lo : lower d G) (v : valid G d A)
    {a : Side V} (ha : a ∈ A) :
    bill G (half A a true) + bill G (half A a false) = bill G A + d := by
  have one (e : Edge V) :
      bit (active (half A a true) e) + bit (active (half A a false) e) =
      bit (active A e) + bit (hit a e) := by
    have iffC : active A e ↔ active (half A a true) e ∨ active (half A a false) e := by
      constructor
      · rintro ⟨b,hb,k⟩
        rcases cover odd v ha hb with q|q
        · exact .inl ⟨b,(member _ _ _ _).mpr ⟨hb,q⟩,k⟩
        · exact .inr ⟨b,(member _ _ _ _).mpr ⟨hb,q⟩,k⟩
      · rintro (⟨b,hb,k⟩|⟨b,hb,k⟩) <;> exact ⟨b,((member _ _ _ _).mp hb).1,k⟩
    have iffB : hit a e ↔ active (half A a true) e ∧ active (half A a false) e := by
      constructor
      · intro eq
        have all (i : Bool) : active (half A a i) e :=
          ⟨a,(member _ _ _ _).mpr ⟨ha,.inl rfl⟩,eq⟩
        exact ⟨all true,all false⟩
      · rintro ⟨⟨b,hb,be⟩,⟨c,hc,ce⟩⟩ same
        obtain ⟨b1,b2⟩ := (member _ _ _ _).mp hb
        obtain ⟨c1,c2⟩ := (member _ _ _ _).mp hc
        have x := opposite odd lo v ha b1 b2
        have y := opposite odd lo v ha c1 c2
        cases eq : a e.1
        · exact be (x e.1 e.2 eq (same.symm.trans eq))
        · exact ce (y e.1 e.2 eq (same.symm.trans eq))
    rw [iffC,iffB]
    by_cases x : active (half A a true) e <;> by_cases y : active (half A a false) e <;>
       simp [bit,x,y]
  have calcAll (L : List (Edge V)) :
      bill L (half A a true)+bill L (half A a false)=bill L A+boundary L a := by
    unfold bill boundary
    induction L with
    | nil => simp [cost]
    | cons e l ih =>
      simp only [cost_cons]
      have q := one e
      omega
  simpa only [v.2.1 a ha] using calcAll G

private theorem bitsLen {X : Type u} (L : List X) (f : X → Bool) (x : X)
    (hx : x ∈ L) (nd : L.Nodup) (h : ∀ z, f z=true ↔ z=x) :
    (L.filter f).length=1 := by
  induction L with
  | nil => simp at hx
  | cons y l ih =>
    have q := List.nodup_cons.mp nd
    rcases List.mem_cons.mp hx with rfl|hl
    · have t : l.filter f = [] := by
        apply List.filter_eq_nil_iff.mpr
        intro a ha
        exact fun u => q.1 ((h a).mp u ▸ ha)
      simp [h,t]
    · have neq : y ≠ x := by
        intro Eq
        exact q.1 (Eq.symm ▸ hl)
      simp [h,neq,ih hl q.2]

private theorem len_split {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (odd : d%2=1) (lo : lower d G) (v : valid G d A)
    {a : Side V} (ha : a ∈ A) :
    (half A a true).length + (half A a false).length = A.length + 1 := by
  have each (b : Side V) (hb : b ∈ A) :
      bit (keep a true b) + bit (keep a false b) = 1+bit (b=a) := by
    by_cases e : b=a
    · simp [bit,keep,e]
    · have c := cover odd v ha hb
      have nc := compatible odd lo (v.2.1 a ha) (v.2.1 b hb)
      simp only [keep,e,false_or] at c
      rcases nc with yes|yes
      · have no := c.resolve_left (not_not.mpr yes)
        simp [bit,keep,yes,e,no]
      · have no := c.resolve_right (not_not.mpr yes)
        simp [bit,keep,yes,e,no]
  have aux (L : List (Side V)) (sub : ∀ b ∈ L, b ∈ A) :
      cost L (keep a true) + cost L (keep a false) =
        L.length + cost L (fun b => b=a) := by
    induction L with
    | nil => simp [cost]
    | cons b L ih =>
      have t := ih fun c h => sub c (List.mem_cons_of_mem b h)
      have u := each b (sub b (by simp))
      simp only [cost_cons,List.length_cons]
      omega
  have z := aux A (fun _ u => u)
  simp only [feeFilter] at z
  rw [bitsLen A (fun b => decide (b=a)) a ha v.1 (by simp)] at z
  exact z

private theorem smaller {A : List (Side V)} {d : Nat} {G : List (Edge V)}
    (odd : d%2=1) (lo : lower d G) (v : valid G d A)
    {a : Side V} (ha : a ∈ A) (split : splitAt A a) (i : Bool) :
    (half A a i).length < A.length := by
  obtain ⟨b,hb,changed,ne⟩ : ∃ b ∈ A, ¬constantAt a (!i) b ∧ b≠a := by
    cases i
    · exact split.1
    · exact split.2
  apply List.length_filter_lt_length_iff_exists.mpr
  refine ⟨b,hb,?_⟩
  simp only [decide_eq_true_eq]
  exact fun k => changed (opposite odd lo v ha hb k)

theorem systemRate {G : List (Edge V)} {d : Nat}
    (odd : d%2=1) (lo : lower d G)
    (A : List (Side V)) (pos : 0<A.length) (v : valid G d A) :
    rate d (bill G A) A.length := by
  by_cases spl : ∃ a ∈ A, splitAt A a
  · obtain ⟨a,ha,h⟩ := spl
    have p (i : Bool) : 0 < (half A a i).length :=
      List.length_pos_of_mem ((member A a a i).mpr ⟨ha,.inl rfl⟩)
    have ht := smaller odd lo v ha h true
    have hf := smaller odd lo v ha h false
    exact addRate (systemRate odd lo _ (p true) (valid_half v a true))
      (systemRate odd lo _ (p false) (valid_half v a false))
      (measure_split odd lo v ha) (len_split odd lo v ha)
  · exact atom odd lo v pos (fun a ha s => spl ⟨a,ha,s⟩)
termination_by A.length

/-- q*d+r designated incidences, including allowance for duplicates.
Only the cuts must be different, up to complementation. -/
theorem oddCutBound {G : List (Edge V)} {d q r : Nat}
    (odd : d%2=1) (lo : lower d G)
    (A : List (Side V)) (v : valid G d A) (one : 0<q) (small : r<d)
    (budget : bill G A ≤ q*d+r) :
    A.length ≤ 3*q-2 + (if d<2*r then 1 else 0) := by
  by_cases pos : 0<A.length
  · have h := rateBound (systemRate odd lo A pos v) (by omega) small budget
    omega
  · omega

/-- A designated-edge predicate version, counting costs on the whole graph. -/
theorem markedOddCutBound {G : List (Edge V)} {d q r : Nat}
    (odd : d%2=1) (lo : lower d G)
    (A : List (Side V)) (v : valid G d A) (one : 0<q) (small : r<d)
    (F : Edge V → Prop) (budget : cost G F ≤ q*d+r)
    (mark : ∀ a ∈ A, ∀ e ∈ G, hit a e → F e) :
    A.length ≤ 3*q-2 + (if d<2*r then 1 else 0) := by
  have charge (L : List (Edge V)) (sub : ∀ e ∈ L, e ∈ G) :
      bill L A ≤ cost L F := by
    unfold bill
    induction L with
    | nil => simp [cost]
    | cons e l ih =>
      rw [cost_cons,cost_cons]
      refine Nat.add_le_add ?_ (ih (fun t ht => sub t (List.mem_cons_of_mem e ht)))
      by_cases u : active A e
      · have f : F e := by
          obtain ⟨a,ha,k⟩ := u
          exact mark a ha e (sub e (by simp)) k
        simp [bit,u,f]
      · simp [bit,u]
  exact oddCutBound odd lo A v one small (Nat.le_trans (charge G (fun _ h => h)) budget)

#print axioms compatible
#print axioms atom
#print axioms systemRate
#print axioms markedOddCutBound

end
end Erdos64.MabelII.OddCuts
