import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Data.List.FinRange

namespace VoltageBarbell
open SimpleGraph

inductive Zone | left | right | onA | onB | onP
  deriving DecidableEq, Repr

def width (a b p : Nat) : Zone → Nat
  | .left | .right => 1
  | .onA => a
  | .onB => b
  | .onP => p

abbrev Site (a b p : Nat) := (z : Zone) × Fin (width a b p z)
abbrev L (a b p : Nat) := (a+1) + (b+1) + 2*(p+1)

structure Block (S : Type*) where
  zone : Zone
  sheet : S
  back : Bool := false
  deriving DecidableEq, Repr

variable {a b p : Nat} {A V S : Type*}
abbrev Placement (a b p : Nat) (A V : Type*) := Site a b p × A → V

def inside (f : Placement a b p A V) (z : Zone) (g : A) : List V :=
  List.ofFn fun i : Fin (width a b p z) => f (⟨z,i⟩,g)

def left (f : Placement a b p A V) (g : A) := f (⟨.left,(0 : Fin 1)⟩,g)
def right (f : Placement a b p A V) (g : A) := f (⟨.right,(0 : Fin 1)⟩,g)

def chunk (f : Placement a b p A V) (val : S → A) (k : Block S) : List V :=
  if k.back then (inside f k.zone (val k.sheet)).reverse else inside f k.zone (val k.sheet)

def render (f : Placement a b p A V) (val : S → A) (ks : List (Block S)) :=
  ks.flatMap (chunk f val)

private theorem chunk_member (f : Placement a b p A V) (val : S → A) (k : Block S)
    {v : V} (h : v ∈ chunk f val k) :
    ∃ i : Fin (width a b p k.zone), f (⟨k.zone,i⟩,val k.sheet) = v := by
  unfold chunk at h
  split at h
  · simpa [inside] using h
  · simpa [inside] using h

theorem unique_render (f : Placement a b p A V) (hf : Function.Injective f)
    (val : S → A) (hv : Function.Injective val) (ks : List (Block S))
    (hk : ks.Pairwise (fun i j => (i.zone,i.sheet) ≠ (j.zone,j.sheet))) :
    (render f val ks).Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro k _
    have hi : (inside f k.zone (val k.sheet)).Nodup := by
      apply List.nodup_ofFn_ofInjective
      intro i j eq
      have h := congrArg Prod.fst (hf eq)
      simpa using h
    unfold chunk
    split
    · exact List.nodup_reverse.mpr hi
    · exact hi
  · apply List.Pairwise.imp _ hk
    intro k j ne v hvv w hww eq
    obtain ⟨i,ri⟩ := chunk_member f val k hvv
    obtain ⟨i',rj⟩ := chunk_member f val j hww
    have same := hf (ri.trans (eq.trans rj.symm))
    apply ne
    exact Prod.ext (congrArg (fun x => x.1.1) same) (hv (congrArg Prod.snd same))

theorem render_length (f : Placement a b p A V) (val : S → A)
    (ks : List (Block S)) :
    (render f val ks).length = (ks.map fun k => width a b p k.zone).sum := by
  induction ks with
  | nil => rfl
  | cons k ks ih =>
    have ch : (chunk f val k).length = width a b p k.zone := by
      simp [chunk, inside, apply_ite List.length]
    simp [render, ch, ← ih]

def Travels {G : SimpleGraph V} (x : V) (interior : List V) (y : V) : Prop :=
  (x :: (interior ++ [y])).IsChain G.Adj

theorem Travels.flip {G : SimpleGraph V} {x y : V} {xs : List V}
    (h : Travels (G:=G) x xs y) : Travels (G:=G) y xs.reverse x := by
  have h' : (x :: (xs ++ [y])).reverse.IsChain G.Adj := by
    apply List.isChain_reverse.mpr
    exact h.imp (fun _ _ e => e.symm)
  simpa [Travels] using h'

theorem Travels.prepend {G : SimpleGraph V} {x y : V} {xs ys : List V}
    (h : Travels (G:=G) x xs y) (h' : (y::ys).IsChain G.Adj) :
    (x::(xs++(y::ys))).IsChain G.Adj := by
  change ((x::xs)++[y]).IsChain G.Adj at h
  have hj := List.IsChain.append_overlap (l₁:=x::xs) (l₂:=[y]) (l₃:=ys) h h' (by simp)
  simpa [List.append_assoc] using hj

structure Configuration (G : SimpleGraph V) (a b p : Nat) {A : Type*} [AddCommGroup A]
    (t u : A) where
  point : Placement a b p A V
  injective : Function.Injective point
  aCircuit : ∀ g, Travels (G:=G) (left point g) (inside point .onA g) (left point (g+t))
  bCircuit : ∀ g, Travels (G:=G) (right point g) (inside point .onB g) (right point (g+u))
  connector : ∀ g, Travels (G:=G) (left point g) (inside point .onP g) (right point g)

theorem actual_cycle {G : SimpleGraph V} (vertices : List V)
    (hn : vertices ≠ []) (hlen : 3 ≤ vertices.length) (hd : vertices.Nodup)
    (h : (vertices ++ [vertices.head hn]).IsChain G.Adj) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = vertices.length := by
  have chain := h.left_of_append
  have closing : G.Adj (vertices.getLast hn) (vertices.head hn) := h.rel_getLast_head_of_append hn (by simp)
  let w := SimpleGraph.Walk.ofSupport vertices hn chain
  have path : w.IsPath := by
    simpa [SimpleGraph.Walk.isPath_def, w, SimpleGraph.Walk.support_ofSupport] using hd
  have wl : w.length = vertices.length - 1 := SimpleGraph.Walk.length_ofSupport hn chain
  have cl : (w.cons closing).length = vertices.length := by
    rw [SimpleGraph.Walk.length_cons, wl]
    omega
  refine ⟨_,w.cons closing,SimpleGraph.Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_,?_,⟩,cl⟩
  · rw [SimpleGraph.Walk.tail_cons]
    exact (SimpleGraph.Walk.isPath_copy w _ _).mpr path
  · rwa [cl]


@[simp] theorem inside_left (f : Placement a b p A V) (g : A) :
    inside f .left g = [left f g] := rfl
@[simp] theorem inside_right (f : Placement a b p A V) (g : A) :
    inside f .right g = [right f g] := rfl

private def four [AddCommGroup A] (t u : A) : Bool × Bool → A
  | (false,false) => 0
  | (true,false) => t
  | (false,true) => u
  | (true,true) => t+u

private theorem four_distinct [AddCommGroup A] {t u : A}
    (ht : t ≠ 0) (hu : u ≠ 0) (hs : u ≠ t) (ho : u ≠ -t) :
    Function.Injective (four t u) := by
  have hn : t+u ≠ 0 := by
    intro eq
    apply ho
    exact eq_neg_of_add_eq_zero_right eq
  have htu : t+u ≠ t := by simpa using hu
  have hut : t+u ≠ u := by simpa using ht
  rintro ⟨s,v⟩ ⟨s',v'⟩ h
  cases s <;> cases v <;> cases s' <;> cases v' <;> simp only [four] at h <;>
    first | rfl | exact (ht h).elim | exact (ht h.symm).elim
          | exact (hu h).elim | exact (hu h.symm).elim
          | exact (hs h).elim | exact (hs h.symm).elim
          | exact (hn h).elim | exact (hn h.symm).elim
          | exact (htu h).elim | exact (htu h.symm).elim
          | exact (hut h).elim | exact (hut h.symm).elim

private def two [AddCommGroup A] (t : A) : Bool → A
  | false => 0
  | true => t

private theorem two_distinct [AddCommGroup A] {t : A} (ht : t ≠ 0) :
    Function.Injective (two t) := by
  intro i j h
  cases i <;> cases j <;> simp_all [two]

private def longPlan : List (Block (Bool × Bool)) :=
  [⟨.left,(false,false),false⟩,⟨.onA,(false,false),false⟩,
   ⟨.left,(true,false),false⟩,⟨.onP,(true,false),false⟩,
   ⟨.right,(true,false),false⟩,⟨.onB,(true,false),false⟩,
   ⟨.right,(true,true),false⟩,⟨.onP,(true,true),true⟩,
   ⟨.left,(true,true),false⟩,⟨.onA,(false,true),true⟩,
   ⟨.left,(false,true),false⟩,⟨.onP,(false,true),false⟩,
   ⟨.right,(false,true),false⟩,⟨.onB,(false,false),true⟩,
   ⟨.right,(false,false),false⟩,⟨.onP,(false,false),true⟩]

theorem cycle_of_distinct_voltages [AddCommGroup A] {G : SimpleGraph V} {t u : A}
    (cfg : Configuration G a b p t u) (ht : t ≠ 0) (hu : u ≠ 0) (hs : u ≠ t) (ho : u ≠ -t) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = 2*L a b p := by
  let xs := render cfg.point (four t u) longPlan
  have hd : xs.Nodup := unique_render cfg.point cfg.injective (four t u) (four_distinct ht hu hs ho) longPlan (by decide)
  have size : xs.length = 2*L a b p := by
    dsimp only [xs]
    rw [render_length]
    simp [longPlan, width, L]; omega
  have hn : xs ≠ [] := by
    intro eq; rw [eq] at size; simp [L] at size
  have head : xs.head hn = left cfg.point 0 := by
    simp [xs, render, longPlan, chunk, four]
  have m0 := (cfg.aCircuit 0)
  have m1 := (cfg.connector t)
  have m2 := (cfg.bCircuit t)
  have m3 := (cfg.connector (t+u)).flip
  have m4 := (cfg.aCircuit u).flip
  have m5 := (cfg.connector u)
  have m6 := (cfg.bCircuit 0).flip
  have m7 := (cfg.connector 0).flip
  simp only [zero_add, add_comm u t] at m0 m1 m2 m3 m4 m5 m6 m7
  have walk :=
    (m0.prepend
      (m1.prepend
        (m2.prepend
          (m3.prepend
            (m4.prepend
              (m5.prepend
                (m6.prepend
                  (m7.prepend
                    (List.IsChain.singleton (R:=G.Adj) (left cfg.point 0))))))))))
  have chain : (xs ++ [xs.head hn]).IsChain G.Adj := by
    rw [head]
    simpa [xs, render, longPlan, chunk, four, List.append_assoc, add_comm u t] using walk
  obtain ⟨v,c,hc,hl⟩ := actual_cycle xs hn (by rw [size]; unfold L; omega) hd chain
  exact ⟨v,c,hc,hl.trans size⟩

private def samePlan : List (Block Bool) :=
  [⟨.left,false,false⟩,⟨.onA,false,false⟩,
   ⟨.left,true,false⟩,⟨.onP,true,false⟩,
   ⟨.right,true,false⟩,⟨.onB,false,true⟩,
   ⟨.right,false,false⟩,⟨.onP,false,true⟩]

theorem cycle_of_equal_voltages [AddCommGroup A] {G : SimpleGraph V} {t u : A}
    (cfg : Configuration G a b p t u) (ht : t ≠ 0) (agree : u = t) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = L a b p := by
  let xs := render cfg.point (two t) samePlan
  have hd : xs.Nodup := unique_render cfg.point cfg.injective (two t) (two_distinct ht) samePlan (by decide)
  have size : xs.length = L a b p := by
    dsimp only [xs]
    rw [render_length]
    simp [samePlan, width, L]; omega
  have hn : xs ≠ [] := by
    intro eq; rw [eq] at size; simp [L] at size
  have head : xs.head hn = left cfg.point 0 := by
    simp [xs, render, samePlan, chunk, two]
  have m0 := (cfg.aCircuit 0)
  have m1 := (cfg.connector t)
  have m2 := (cfg.bCircuit 0).flip
  have m3 := (cfg.connector 0).flip
  simp only [agree, zero_add] at m0 m1 m2 m3
  have walk :=
    (m0.prepend
      (m1.prepend
        (m2.prepend
          (m3.prepend
            (List.IsChain.singleton (R:=G.Adj) (left cfg.point 0))))))
  have chain : (xs ++ [xs.head hn]).IsChain G.Adj := by
    rw [head]
    simpa [xs, render, samePlan, chunk, two, List.append_assoc, agree] using walk
  obtain ⟨v,c,hc,hl⟩ := actual_cycle xs hn (by rw [size]; unfold L; omega) hd chain
  exact ⟨v,c,hc,hl.trans size⟩

private def oppositePlan : List (Block Bool) :=
  [⟨.left,false,false⟩,⟨.onA,false,false⟩,
   ⟨.left,true,false⟩,⟨.onP,true,false⟩,
   ⟨.right,true,false⟩,⟨.onB,true,false⟩,
   ⟨.right,false,false⟩,⟨.onP,false,true⟩]

theorem cycle_of_opposite_voltages [AddCommGroup A] {G : SimpleGraph V} {t u : A}
    (cfg : Configuration G a b p t u) (ht : t ≠ 0) (agree : u = -t) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ c.length = L a b p := by
  let xs := render cfg.point (two t) oppositePlan
  have hd : xs.Nodup := unique_render cfg.point cfg.injective (two t) (two_distinct ht) oppositePlan (by decide)
  have size : xs.length = L a b p := by
    dsimp only [xs]
    rw [render_length]
    simp [oppositePlan, width, L]; omega
  have hn : xs ≠ [] := by
    intro eq; rw [eq] at size; simp [L] at size
  have head : xs.head hn = left cfg.point 0 := by
    simp [xs, render, oppositePlan, chunk, two]
  have m0 := (cfg.aCircuit 0)
  have m1 := (cfg.connector t)
  have m2 := (cfg.bCircuit t)
  have m3 := (cfg.connector 0).flip
  simp only [agree, zero_add, add_neg_cancel] at m0 m1 m2 m3
  have walk :=
    (m0.prepend
      (m1.prepend
        (m2.prepend
          (m3.prepend
            (List.IsChain.singleton (R:=G.Adj) (left cfg.point 0))))))
  have chain : (xs ++ [xs.head hn]).IsChain G.Adj := by
    rw [head]
    simpa [xs, render, oppositePlan, chunk, two, List.append_assoc, agree] using walk
  obtain ⟨v,c,hc,hl⟩ := actual_cycle xs hn (by rw [size]; unfold L; omega) hd chain
  exact ⟨v,c,hc,hl.trans size⟩

/-- Two disjoint base circuits with nonzero commuting voltages, joined by a path.
All three interiors and both origins have their actual lifted vertex placements.
The first two natural parameters count circuit interior vertices, and the last
counts the interior vertices of the joining path, allowing a single-edge join. -/
theorem commutator_cycle [AddCommGroup A] {G : SimpleGraph V} {t u : A}
    (cfg : Configuration G a b p t u) (ht : t ≠ 0) (hu : u ≠ 0) :
    ∃ (v : V) (c : G.Walk v v), c.IsCycle ∧ (c.length = L a b p ∨ c.length = 2*L a b p) := by
  by_cases hs : u = t
  · obtain ⟨v,c,h,d⟩ := cycle_of_equal_voltages cfg ht hs
    exact ⟨v,c,h,Or.inl d⟩
  by_cases ho : u = -t
  · obtain ⟨v,c,h,d⟩ := cycle_of_opposite_voltages cfg ht ho
    exact ⟨v,c,h,Or.inl d⟩
  obtain ⟨v,c,h,d⟩ := cycle_of_distinct_voltages cfg ht hu hs ho
  exact ⟨v,c,h,Or.inr d⟩

#print axioms commutator_cycle

variable {W : Type*}

def originPlacement [AddCommGroup A] (v : Site a b p → W) (q : Site a b p → A) :
    Placement a b p A (W × A) :=
  fun x => (v x.1,q x.1+x.2)

private theorem origin_injective [AddCommGroup A] {v : Site a b p → W}
    (hv : Function.Injective v) (q : Site a b p → A) :
    Function.Injective (originPlacement v q) := by
  rintro ⟨s,g⟩ ⟨s',g'⟩ eq
  have base : s = s' := hv (congrArg Prod.fst eq)
  subst s'
  exact Prod.ext rfl (add_left_cancel (congrArg Prod.snd eq))

private def shift [AddCommGroup A] (g : A) (x : W × A) := (x.1,x.2+g)

private theorem shift_inside [AddCommGroup A] (v : Site a b p → W)
    (q : Site a b p → A) (z : Zone) (x g : A) :
    (inside (originPlacement v q) z x).map (shift g) =
      inside (originPlacement v q) z (x+g) := by
  simp [inside, originPlacement, shift, add_assoc, Function.comp_def]

private theorem shift_left [AddCommGroup A] (v : Site a b p → W)
    (q : Site a b p → A) (x g : A) :
    shift g (left (originPlacement v q) x) = left (originPlacement v q) (x+g) := by
  simp [shift,left,originPlacement,add_assoc]

private theorem shift_right [AddCommGroup A] (v : Site a b p → W)
    (q : Site a b p → A) (x g : A) :
    shift g (right (originPlacement v q) x) = right (originPlacement v q) (x+g) := by
  simp [shift,right,originPlacement,add_assoc]

private theorem move_travel [AddCommGroup A] {G : SimpleGraph (W × A)}
    (preserve : ∀ x y, G.Adj x y → ∀ g : A, G.Adj (shift g x) (shift g y))
    {x y : W × A} {xs : List (W × A)} (h : Travels (G:=G) x xs y) (g : A) :
    Travels (G:=G) (shift g x) (xs.map (shift g)) (shift g y) := by
  simpa [Travels] using List.isChain_map_of_isChain (shift g) (fun x y e => preserve x y e g) h

/-- In a voltage graph it suffices to give the three paths once, on chosen
origin sheets. The origin function q records the prefix voltages at each
base site. Translating these three paths proves every sheet in Configuration. -/
theorem commutator_in_voltage_cover [AddCommGroup A] (base : SimpleGraph W)
    (G : SimpleGraph (W × A)) (label : W → W → A)
    (rule : ∀ x y, G.Adj x y ↔ base.Adj x.1 y.1 ∧ y.2=x.2+label x.1 y.1)
    (v : Site a b p → W) (hv : Function.Injective v) (q : Site a b p → A)
    (t u : A) (ht : t ≠ 0) (hu : u ≠ 0)
    (ca : Travels (G:=G) (left (originPlacement v q) 0)
      (inside (originPlacement v q) .onA 0) (left (originPlacement v q) t))
    (cb : Travels (G:=G) (right (originPlacement v q) 0)
      (inside (originPlacement v q) .onB 0) (right (originPlacement v q) u))
    (cp : Travels (G:=G) (left (originPlacement v q) 0)
      (inside (originPlacement v q) .onP 0) (right (originPlacement v q) 0)) :
    ∃ (x : W × A) (c : G.Walk x x), c.IsCycle ∧ (c.length = L a b p ∨ c.length = 2*L a b p) := by
  have preserve : ∀ x y, G.Adj x y → ∀ g : A, G.Adj (shift g x) (shift g y) := by
    intro x y h g
    obtain ⟨he,hs⟩ := (rule _ _).mp h
    apply (rule _ _).mpr
    exact ⟨he,by simp [shift,hs,add_right_comm]⟩
  apply commutator_cycle (t:=t) (u:=u) _ ht hu
  refine ⟨originPlacement v q, origin_injective hv q, ?_, ?_, ?_⟩
  · intro g
    simpa [shift_left, shift_inside, add_comm t g] using move_travel preserve ca g
  · intro g
    simpa [shift_right, shift_inside, add_comm u g] using move_travel preserve cb g
  · intro g
    simpa [shift_left, shift_right, shift_inside] using move_travel preserve cp g

#print axioms commutator_in_voltage_cover
end VoltageBarbell
