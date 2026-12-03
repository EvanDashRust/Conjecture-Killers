import ClassTwoSeparation
import VoltageBarbell

namespace ClassTwoTheta
open ClassTwoSeparation
open SimpleGraph

abbrev Edge := Nat × Nat
abbrev Arm := List Nat

structure Row where
  arms : List Arm
  word : List Nat
  length : Nat

structure Arc where
  src : Nat
  dst : Nat
  delta : Coord
  deriving DecidableEq

structure Visit where
  v : Nat
  s : Coord
  deriving DecidableEq

def zero : Coord := ⟨0,0,0⟩

def delta (arm : Nat) (back : Bool) : Coord :=
  let e : ℤ := if back then -1 else 1
  if arm=1 then ⟨e,0,0⟩ else if arm=2 then ⟨0,e,0⟩ else zero

def pairs (p : Arm) : List Edge := p.zip p.tail

def segments (arms : List Arm) (a : Nat) (back : Bool) : List Arc :=
  let es := pairs (arms[a]?.getD [])
  let ss := es.zipIdx.map fun (e,j) =>
    let d := if j+1=es.length then delta a back else zero
    if back then ⟨e.2,e.1,d⟩ else ⟨e.1,e.2,d⟩
  if back then ss.reverse else ss

def allowed (r : Row) : List Arc :=
  (List.range 3).flatMap fun a => segments r.arms a false ++ segments r.arms a true

def events (r : Row) : List Arc :=
  r.word.zipIdx.flatMap fun (a,j) => segments r.arms a (j%2=1)

def record (s : Coord) : List Arc → List Visit
  | [] => []
  | a::as => ⟨a.src,s⟩ :: record (step s a.delta) as

def trace (r : Row) := record zero (events r)

def validStep (es : List Arc) (v w : Visit) : Bool :=
  es.any fun a => a.src==v.v && a.dst==w.v && step v.s a.delta==w.s

def small (z : ℤ) : Bool := z.natAbs==1 || z.natAbs==2

def apart (v w : Visit) : Bool := v.v != w.v || small (v.s.x-w.s.x) ||
  small (v.s.y-w.s.y) || (v.s.x==w.s.x && v.s.y==w.s.y && small (v.s.z-w.s.z))

def onTrace (r : Row) (k : Nat) : Prop :=
  let vs := trace r
  vs.length = r.length ∧ 3≤r.length ∧
    (∀ v ∈ vs, v.v < k) ∧ vs.Pairwise (fun a b => apart a b=true) ∧
    (vs++vs.take 1).IsChain (fun a b => validStep (allowed r) a b=true)

instance (r : Row) (k : Nat) : Decidable (onTrace r k) := by unfold onTrace; infer_instance

private theorem small_sound {z : ℤ} (h : small z=true) : SignedDyadic z := by
  apply (signedDyadic_iff_natAbs z).mpr
  simp [small] at h
  rcases h with h|h
  · exact ⟨0,by simpa using h⟩
  · exact ⟨1,by simpa using h⟩

variable {V G : Type*} [Group G] {t u c : G}
variable {graph : SimpleGraph V}

/-- An embedding of the normalized theta lift. Off-range labels in point are immaterial. -/
structure Hosting (graph : SimpleGraph V) (k : Nat) (r : Row) (t u c : G) where
  point : Nat × G → V
  injective : ∀ {v w : Nat × G}, v.1 < k → w.1 < k → point v=point w → v=w
  follows : ∀ a ∈ allowed r, ∀ s : G,
    graph.Adj (point (a.src,s)) (point (a.dst,s * eval t u c a.delta))

theorem physical_cycle [Finite G] (rel : Relations t u c) (odd : Odd (Nat.card G))
    (hc : c≠1) {k : Nat} {r : Row} (w : onTrace r k) (cfg : Hosting graph k r t u c) :
    ∃ (v : V) (loop : graph.Walk v v), loop.IsCycle ∧ loop.length=r.length := by
  obtain ⟨hl,hn,range,apartness,chain⟩ := w
  let vs := trace r
  let f (v : Visit) := cfg.point (v.v,eval t u c v.s)
  have unique : (vs.map f).Nodup := by
    rw [List.Nodup, List.pairwise_map]
    apply List.Pairwise.imp_of_mem _ apartness
    intro a b ha hb good same
    have h := cfg.injective (range a ha) (range b hb) same
    have hv : a.v=b.v := congrArg Prod.fst h
    have hs : eval t u c a.s=eval t u c b.s := congrArg Prod.snd h
    simp [apart,hv] at good
    rcases good with (s|s)|⟨⟨x,y⟩,z⟩
    · exact separates_of_odd_card rel odd hc (Or.inl (small_sound s)) hs
    · exact separates_of_odd_card rel odd hc (Or.inr (Or.inl (small_sound s))) hs
    · exact separates_of_odd_card rel odd hc (Or.inr (Or.inr ⟨x,y,small_sound z⟩)) hs
  have hne : vs.map f ≠ [] := by
    intro h; have l := congrArg List.length h
    simp only [List.length_map,List.length_nil] at l
    change (trace r).length=0 at l
    omega
  have startAux (l : List V) (hl : l ≠ []) : l.take 1 = [l.head hl] := by
    cases l with
    | nil => contradiction
    | cons x xs => simp
  have start := startAux _ hne
  have linked : ((vs.map f)++[(vs.map f).head hne]).IsChain graph.Adj := by
    rw [← start, ← List.map_take, ← List.map_append, List.isChain_map]
    apply chain.imp
    intro a b h
    obtain ⟨e,he,check⟩ := List.any_eq_true.mp h
    simp only [Bool.and_eq_true, beq_iff_eq] at check
    obtain ⟨⟨src,dst⟩,pos⟩ := check
    have mul : eval t u c (step a.s e.delta) = eval t u c a.s * eval t u c e.delta :=
      (phase_mul rel _ _ _ _ _ _).symm
    change graph.Adj (cfg.point (a.v,eval t u c a.s)) (cfg.point (b.v,eval t u c b.s))
    rw [← src,← dst,← pos,mul]
    exact cfg.follows e he _
  have fact : (vs.map f).length = r.length := by simpa [vs] using hl
  obtain ⟨v,q,cyc,len⟩ := VoltageBarbell.actual_cycle _ hne (by omega) unique linked
  exact ⟨v,q,cyc,len.trans fact⟩

def undirected (e : Edge) : Edge := (min e.1 e.2,max e.1 e.2)

def supported (es : List Edge) (r : Row) : Bool :=
  r.arms.length == 3 && r.arms.all (fun p => decide (p.Nodup) &&
    p.length >= 2 && (pairs p).all (fun e => es.contains (undirected e))) &&
  r.word.all (fun a => a<3)

/-- Signed fundamental coedge counts of an actual oriented path. -/
def counts (p : Arm) (e : Edge) : ℤ :=
  ((pairs p).count e : ℤ) - ((pairs p).count (e.2,e.1) : ℤ)

def wedgePairs (chords : List Edge) : List (Edge × Edge) :=
  chords.zipIdx.flatMap fun (e,i) => (chords.drop (i+1)).map fun f => (e,f)

def coefficient (r : Row) (e f : Edge) : ℤ :=
  let p := r.arms[0]?.getD []
  let a := r.arms[1]?.getD []
  let b := r.arms[2]?.getD []
  (counts a e-counts p e)*(counts b f-counts p f) -
    (counts a f-counts p f)*(counts b e-counts p e)

def wedge (chords : List Edge) (r : Row) : List ℤ :=
  (wedgePairs chords).map fun (e,f) => coefficient r e f

def treeOK (n : Nat) (edges chords : List Edge) : Bool := Id.run do
  let tree := edges.filter fun e => !(chords.contains e)
  let mut seen : List Nat := [0]
  for _ in List.range n do
    for e in tree do
      if seen.contains e.1 && !(seen.contains e.2) then seen := e.2 :: seen
      if seen.contains e.2 && !(seen.contains e.1) then seen := e.1 :: seen
  return decide chords.Nodup && decide edges.Nodup && edges.all (fun e => e.1<e.2 && e.2<n) &&
    chords.all (fun e => edges.contains e) && tree.length+1 == n &&
    (List.range n).all (fun v => seen.contains v)

#print axioms physical_cycle
end ClassTwoTheta
