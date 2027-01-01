import Std

/-!
The simultaneous deletion step of pair_outer.md in a binary cycle space.
A circuit means a nonzero vector of minimal support. The starting graph
supplies a forest outside F and one circuit with a companion for each f.
No later deletion loses all circuits through any one designation.
-/
namespace Erdos64.MabelII.PairForest
open Classical

universe u
variable {E : Type u}

abbrev Vec (E : Type u) := E → Bool

def add (x y : Vec E) : Vec E := fun a => x a ^^ y a

def Sub (x y : Vec E) : Prop := ∀ e, x e = true → y e = true

def Circuit (S : Vec E → Prop) (x : Vec E) : Prop :=
  S x ∧ (∃ e, x e = true) ∧
    ∀ y, S y → (∃ e, y e = true) → Sub y x → Sub x y

structure Frame (E : Type u) where
  all : List E
  complete : ∀ e, e ∈ all
  S : Vec E → Prop
  F : E → Prop
  linear : ∀ {x y}, S x → S y → S (add x y)
  forest : ∀ {x}, S x → (∃ e, x e = true) → ∃ f, F f ∧ x f = true
  partners : ∀ f, F f → ∃ x, Circuit S x ∧ x f = true ∧
                         ∃ g, F g ∧ g ≠ f ∧ x g = true

theorem least {X : Type u} (m : X → Nat) (P : X → Prop) (start : ∃ a, P a) :
    ∃ a, P a ∧ ∀ b, P b → m a ≤ m b := by
  suffices ∀ n, (∃ a, P a ∧ m a = n) → ∃ a, P a ∧ ∀ b, P b → m a ≤ m b by
    obtain ⟨a,h⟩ := start
    exact this (m a) ⟨a,h,rfl⟩
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    rintro ⟨a,ha,hna⟩
    by_cases h : ∃ b, P b ∧ m b < n
    · obtain ⟨b,hb,hlt⟩ := h
      exact ih (m b) hlt ⟨b,hb,rfl⟩
    · refine ⟨a,ha,fun b hb => ?_⟩
      rw [hna]
      exact Nat.le_of_not_gt (fun hlt => h ⟨b,hb,hlt⟩)

variable (G : Frame E)

def Single (x : Vec E) (f : E) : Prop :=
  G.S x ∧ G.F f ∧ x f = true ∧ ∀ g, G.F g → x g = true → g = f

def Free (a : E) : Prop :=
  ¬ G.F a ∧ ∃ f x y, Single G x f ∧ G.S y ∧
     x a = true ∧ y a = false ∧ y f = true

def Hit (D : List E) : Prop :=
  ∀ f x, Single G x f → ∃ a, a ∈ D ∧ x a = true

def Private (D : List E) (a f : E) (x : Vec E) : Prop :=
  Single G x f ∧ x a = true ∧ ∀ b, b ∈ D → b ≠ a → x b = false

def Off (D : List E) (x : Vec E) : Prop := ∀ a, a ∈ D → x a = false

theorem single_unique {x y : Vec E} {f : E}
    (hx : Single G x f) (hy : Single G y f) : x = y := by
  apply Classical.byContradiction
  intro ne
  have nz : ∃ a, add x y a = true := by
    apply Classical.byContradiction
    intro no
    apply ne
    funext a
    have h : add x y a = false := Bool.eq_false_iff.mpr (fun h => no ⟨a,h⟩)
    change (x a ^^ y a) = false at h
    cases xx : x a <;> cases yy : y a <;> simp [xx,yy] at h ⊢
  obtain ⟨g,hg,h⟩ := G.forest (G.linear hx.1 hy.1) nz
  by_cases hgf : g = f
  · subst g
    simp [add,hx.2.2.1,hy.2.2.1] at h
  · have a := Bool.eq_false_iff.mpr (fun t => hgf (hx.2.2.2 g hg t))
    have b := Bool.eq_false_iff.mpr (fun t => hgf (hy.2.2.2 g hg t))
    simp [add,a,b] at h

theorem hits_exist :
    ∃ D, Hit G D ∧ ∀ a, a ∈ D → Free G a := by
  refine ⟨G.all.filter (fun a => decide (Free G a)),?_,?_⟩
  · intro f x hx
    obtain ⟨y,cy,yf,g,hg,diff,yg⟩ := G.partners f hx.2.1
    have h : ∃ a, x a = true ∧ y a = false := by
      apply Classical.byContradiction
      intro no
      have sub : Sub x y := by
        intro a xa
        cases ya : y a with
        | true => rfl
        | false => exact False.elim (no ⟨a,xa,ya⟩)
      have back := cy.2.2 x hx.1 ⟨f,hx.2.2.1⟩ sub
      exact diff (hx.2.2.2 g hg (back g yg))
    obtain ⟨a,xa,ya⟩ := h
    have fa : Free G a := by
      refine ⟨?_,f,x,y,hx,cy.1,xa,ya,yf⟩
      intro ha
      have af := hx.2.2.2 a ha xa
      rw [af,yf] at ya
      contradiction
    exact ⟨a,List.mem_filter.mpr ⟨G.complete a,by simp [fa]⟩,xa⟩
  · intro a h
    exact of_decide_eq_true (List.mem_filter.mp h).2

theorem min_hit :
    ∃ D, Hit G D ∧ (∀ a, a ∈ D → Free G a) ∧
      ∀ a, a ∈ D → ∃ f x, Private G D a f x := by
  obtain ⟨D,⟨hit,free⟩,small⟩ :=
    least List.length (fun D => Hit G D ∧ ∀ a, a ∈ D → Free G a) (hits_exist G)
  refine ⟨D,hit,free,?_⟩
  intro a ha
  let T := D.filter (fun b => decide (b ≠ a))
  have lt : T.length < D.length :=
    List.length_filter_lt_length_iff_exists.mpr ⟨a,ha,by simp⟩
  have no : ¬ Hit G T := fun h =>
    Nat.not_le_of_gt lt (small T ⟨h,fun b hb => free b (List.mem_filter.mp hb).1⟩)
  apply Classical.byContradiction
  intro bad
  apply no
  intro f x hx
  by_cases h : ∃ b, b ∈ T ∧ x b = true
  · exact h
  · have vanish : ∀ b, b ∈ D → b ≠ a → x b = false := by
      intro b hb ba
      exact Bool.eq_false_iff.mpr (fun e =>
        h ⟨b,List.mem_filter.mpr ⟨hb,by simp [ba]⟩,e⟩)
    obtain ⟨b,hb,xb⟩ := hit f x hx
    have ba : b = a := by
      apply Classical.byContradiction
      intro ne
      rw [vanish b hb ne] at xb
      contradiction
    subst b
    exact False.elim (bad ⟨f,x,hx,xb,vanish⟩)

theorem absent {a f : E} {x : Vec E} (hx : Single G x f)
    (ha : Free G a) (xa : x a = true) :
    ∃ y, G.S y ∧ y f = true ∧ y a = false := by
  obtain ⟨_,g,z,w,hz,hw,za,wa,wg⟩ := ha
  by_cases eq : g = f
  · subst g; exact ⟨w,hw,wg,wa⟩
  · have zf : z f = false :=
      Bool.eq_false_iff.mpr (fun h => eq (hz.2.2.2 f hx.2.1 h).symm)
    exact ⟨add x z,G.linear hx.1 hz.1,by simp [add,zf,hx.2.2.1],by simp [add,xa,za]⟩

-- Clear a requested list of positions, while preserving every other
-- deleted position. For the vector used to start, each needed pivot
-- has a private cycle avoiding the one requested mark.
theorem clear_list {D : List E} {x : Vec E} {f : E} (sx : G.S x)
    (pivots : ∀ a, a ∈ D → x a = true →
      ∃ g y, Private G D a g y ∧ y f = false)
    (L : List E) (ll : ∀ a, a ∈ L → a ∈ D) :
    ∃ y, G.S y ∧ y f = x f ∧ Off L y ∧
                                ∀ b, b ∈ D → b ∉ L → y b = x b := by
  induction L with
  | nil => exact ⟨x,sx,rfl,by simp [Off],fun _ _ _ => rfl⟩
  | cons a L ih =>
    have ad := ll a (by simp)
    obtain ⟨y,sy,yf,hy,rest⟩ := ih (fun b h => ll b (by simp [h]))
    by_cases ya : y a = true
    · have al : a ∉ L := by
        intro h
        rw [hy a h] at ya
        contradiction
      have xa := (rest a ad al).symm.trans ya
      obtain ⟨g,z,⟨hz,za,miss⟩,zf⟩ := pivots a ad xa
      refine ⟨add y z,G.linear sy hz.1,by simp [add,zf,yf],?_,?_⟩
      · intro b h
        rcases List.mem_cons.mp h with h | h
        · subst b; simp [add,za,ya]
        · have ba : b ≠ a := fun e => al (e ▸ h)
          have bd := ll b (by simp [h])
          simp [add,hy b h,miss b bd ba]
      · intro b bd bl
        simp at bl
        simp [add,miss b bd bl.1,rest b bd bl.2]
    · refine ⟨y,sy,yf,?_,?_⟩
      · intro b h
        rcases List.mem_cons.mp h with h | h
        · subst b; exact Bool.eq_false_iff.mpr ya
        · exact hy b h
      · intro b bd bl
        exact rest b bd (fun h => bl (by simp [h]))

theorem keep_one {D : List E} (free : ∀ a, a ∈ D → Free G a)
    (priv : ∀ a, a ∈ D → ∃ f x, Private G D a f x)
    (f : E) (hf : G.F f) :
    ∃ x, G.S x ∧ x f = true ∧ Off D x := by
  have start : ∃ x, G.S x ∧ x f = true ∧
                  ∀ a, a ∈ D → (∃ y, Private G D a f y) → x a = false := by
    by_cases h : ∃ b, b ∈ D ∧ ∃ z, Private G D b f z
    · obtain ⟨b,bd,z,hz⟩ := h
      obtain ⟨x,sx,xf,xb⟩ := absent G hz.1 (free b bd) hz.2.1
      refine ⟨x,sx,xf,?_⟩
      rintro a ad ⟨y,hy⟩
      have same := single_unique G hy.1 hz.1
      by_cases ab : a = b
      · rw [ab,xb]
      · have hya := hy.2.1
        rw [same,hz.2.2 a ad ab] at hya
        contradiction
    · obtain ⟨x,cx,xf,_⟩ := G.partners f hf
      exact ⟨x,cx.1,xf,fun a ad m => False.elim (h ⟨a,ad,m⟩)⟩
  obtain ⟨x,sx,xf,avoid⟩ := start
  have pivots : ∀ a, a ∈ D → x a = true →
      ∃ g y, Private G D a g y ∧ y f = false := by
    intro a ad xa
    obtain ⟨g,y,hy⟩ := priv a ad
    refine ⟨g,y,hy,Bool.eq_false_iff.mpr ?_⟩
    intro yf
    have e := hy.1.2.2.2 f hf yf
    subst g
    rw [avoid a ad ⟨y,hy⟩] at xa
    contradiction
  obtain ⟨y,sy,yf,off,_⟩ := clear_list G sx pivots D (fun _ h => h)
  exact ⟨y,sy,yf.trans xf,off⟩

theorem smaller {x y : Vec E} (sub : Sub y x) {a : E}
    (ya : y a = false) (xa : x a = true) :
    (G.all.filter y).length < (G.all.filter x).length := by
  have eq : (fun e => y e && x e) = y := by
    funext e
    by_cases h : y e = true
    · simp [sub e h,h]
    · simp [Bool.eq_false_iff.mpr h]
  have lt : ((G.all.filter x).filter y).length < (G.all.filter x).length :=
    List.length_filter_lt_length_iff_exists.mpr
      ⟨a,List.mem_filter.mpr ⟨G.complete a,xa⟩,by simp [ya]⟩
  rw [List.filter_filter,eq] at lt
  exact lt

theorem circuit_through {x : Vec E} {f : E} (sx : G.S x) (xf : x f = true) :
    ∃ y, Circuit G.S y ∧ y f = true ∧ Sub y x := by
  obtain ⟨y,⟨sy,yf,sub⟩,small⟩ :=
    least (fun y => (G.all.filter y).length)
      (fun y => G.S y ∧ y f = true ∧ Sub y x) ⟨x,sx,xf,fun _ h => h⟩
  refine ⟨y,⟨sy,⟨f,yf⟩,?_⟩,yf,sub⟩
  intro z sz nz zy
  have zx : Sub z x := fun b hb => sub b (zy b hb)
  by_cases zf : z f = true
  · intro a ya
    apply Classical.byContradiction
    intro no
    exact (Nat.not_lt_of_ge (small z ⟨sz,zf,zx⟩))
             (smaller G zy (Bool.eq_false_iff.mpr no) ya)
  · obtain ⟨a,za⟩ := nz
    have azy : Sub (add y z) y := by
      intro i h
      cases hz : z i with
      | false => simpa [add,hz] using h
      | true => exact zy i hz
    have lift : Sub (add y z) x := fun i h => sub i (azy i h)
    have sf : add y z f = true := by simp [add,yf,Bool.eq_false_iff.mpr zf]
    have vanish : add y z a = false := by simp [add,za,zy a za]
    exact False.elim ((Nat.not_lt_of_ge (small _ ⟨G.linear sy sz,sf,lift⟩))
              (smaller G azy vanish (zy a za)))

theorem delete_singletons :
    ∃ D : List E, (∀ a, a ∈ D → ¬ G.F a) ∧
      (∀ f, G.F f → ∃ y, Circuit G.S y ∧ y f = true ∧ Off D y) ∧
      (∀ y, G.S y → Off D y → (∃ a, y a = true) →
        ∃ f g, G.F f ∧ G.F g ∧ f ≠ g ∧ y f = true ∧ y g = true) := by
  obtain ⟨D,hit,free,priv⟩ := min_hit G
  refine ⟨D,fun a h => (free a h).1,?_,?_⟩
  · intro f hf
    obtain ⟨x,sx,xf,hx⟩ := keep_one G free priv f hf
    obtain ⟨y,cy,yf,sub⟩ := circuit_through G sx xf
    refine ⟨y,cy,yf,?_⟩
    intro a h
    apply Bool.eq_false_iff.mpr
    intro ya
    have xa := sub a ya
    rw [hx a h] at xa
    contradiction
  · intro y sy hy nz
    obtain ⟨f,hf,yf⟩ := G.forest sy nz
    apply Classical.byContradiction
    intro no
    have lone : Single G y f := by
      refine ⟨sy,hf,yf,?_⟩
      intro g hg yg
      apply Classical.byContradiction
      intro ne
      exact no ⟨f,g,hf,hg,Ne.symm ne,yf,yg⟩
    obtain ⟨a,ad,ya⟩ := hit f y lone
    rw [hy a ad] at ya
    contradiction

#print axioms delete_singletons

end Erdos64.MabelII.PairForest
