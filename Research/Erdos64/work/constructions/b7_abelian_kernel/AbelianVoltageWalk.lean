import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Data.List.FinRange

namespace AbelianVoltage

open SimpleGraph

variable {V D A : Type*} [AddCommGroup D] [AddCommGroup A]

/-- The fiber over a base vertex is the whole additive group. The sheet
coordinate is increased by the image of the oriented edge label. -/
def cover (G : SimpleGraph V) (label : V → V → D)
    (antisym : ∀ u v, label v u = -label u v) (φ : D →+ A) :
    SimpleGraph (V × A) where
  Adj x y := G.Adj x.1 y.1 ∧ y.2 = x.2 + φ (label x.1 y.1)
  symm := by
    constructor
    intro x y h
    refine ⟨h.1.symm, ?_⟩
    rw [antisym x.1 y.1, map_neg, h.2]
    simp
  loopless := by
    constructor
    intro x h
    exact G.loopless.irrefl x.1 h.1

private theorem cyclicList {W : Type*} {G : SimpleGraph W}
    (vertices : List W) (hn : vertices ≠ []) (hlen : 3 ≤ vertices.length)
    (distinct : vertices.Nodup) (chain : vertices.IsChain G.Adj)
    (closing : G.Adj (vertices.getLast hn) (vertices.head hn)) :
    ∃ (v : W) (c : G.Walk v v), c.IsCycle ∧ c.length = vertices.length := by
  let p := SimpleGraph.Walk.ofSupport vertices hn chain
  have hp : p.IsPath := by
    simpa [SimpleGraph.Walk.isPath_def, p, SimpleGraph.Walk.support_ofSupport] using distinct
  have plen : p.length = vertices.length - 1 := SimpleGraph.Walk.length_ofSupport hn chain
  use vertices.getLast hn, p.cons closing
  have length_eq : (p.cons closing).length = vertices.length := by
    rw [SimpleGraph.Walk.length_cons, plen]
    omega
  refine ⟨SimpleGraph.Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨?_, ?_⟩, length_eq⟩
  · rw [SimpleGraph.Walk.tail_cons]
    exact (SimpleGraph.Walk.isPath_copy p _ _).mpr hp
  · rwa [length_eq]

private theorem cycleOfSequence {W : Type*} {G : SimpleGraph W} {n : Nat}
    (hn : 3 ≤ n) (t : Nat → W) (hstep : ∀ i < n, G.Adj (t i) (t (i+1)))
    (hclose : t n = t 0) (hne : ∀ i j, i < j → j < n → t i ≠ t j) :
    ∃ (v : W) (c : G.Walk v v), c.IsCycle ∧ c.length = n := by
  let seq := List.ofFn (fun i : Fin n => t i.val)
  have hlen : seq.length = n := List.length_ofFn
  have nonempty : seq ≠ [] := by
    intro h
    rw [h] at hlen
    simp at hlen
    omega
  have inj : Function.Injective (fun i : Fin n => t i.val) := by
    intro i j he
    apply Fin.ext
    rcases lt_trichotomy i.val j.val with h|h|h
    · exact (hne _ _ h j.isLt he).elim
    · exact h
    · exact (hne _ _ h i.isLt he.symm).elim
  have distinct : seq.Nodup := List.nodup_ofFn_ofInjective inj
  have chain : seq.IsChain G.Adj := by
    apply List.isChain_iff_getElem.mpr
    intro i hi
    simp only [seq, List.getElem_ofFn]
    exact hstep i (by omega)
  have last : seq.getLast nonempty = t (n-1) := by
    simp [List.getLast_eq_getElem, seq]
  have first : seq.head nonempty = t 0 := by
    simp [List.head_eq_getElem, seq]
  have closing : G.Adj (seq.getLast nonempty) (seq.head nonempty) := by
    rw [last, first, ← hclose]
    have h := hstep (n-1) (by omega)
    simpa only [show n-1+1=n by omega] using h
  simpa only [hlen] using cyclicList seq nonempty (by omega) distinct chain closing

/-- A zero total voltage closes the lifted walk. A nonzero voltage gap at every
proper return to a base vertex makes the lifted vertices distinct. No finiteness
or characteristic hypothesis is imposed on the target group. -/
theorem cycle_of_prefixes (G : SimpleGraph V) (label : V → V → D)
    (antisym : ∀ u v, label v u = -label u v) (φ : D →+ A)
    {n : Nat} (hn : 3 ≤ n) (v : Nat → V) (p : Nat → D)
    (step : ∀ i < n, G.Adj (v i) (v (i+1)) ∧
       p (i+1) = p i + label (v i) (v (i+1)))
    (closed : v n = v 0) (total : φ (p n - p 0) = 0)
    (gaps : ∀ i j, i < j → j < n → v i = v j → φ (p j - p i) ≠ 0) :
    ∃ (x : V × A) (c : (cover G label antisym φ).Walk x x), c.IsCycle ∧ c.length = n := by
  let lifted (i : Nat) : V × A := (v i, φ (p i))
  apply cycleOfSequence hn lifted
  · intro i hi
    obtain ⟨edge, update⟩ := step i hi
    exact ⟨edge, by simp [lifted, update, map_add]⟩
  · apply Prod.ext
    · exact closed
    · exact sub_eq_zero.mp (by simpa only [map_sub] using total)
  · intro i j hij hj eq
    apply gaps i j hij hj (congrArg Prod.fst eq)
    have h : φ (p i) = φ (p j) := congrArg Prod.snd eq
    simp [map_sub, h]

/-- Prefix sums before each listed vertex, including the last return edge. -/
def sumBefore (label : V → V → D) (v : Nat → V) : Nat → D
  | 0 => 0
  | i+1 => sumBefore label v i + label (v i) (v (i+1))

/-- Read the listed vertices and then return to the initial vertex. -/
def readWalk (start : V) (tail : List V) (i : Nat) : V :=
  ((start :: tail)[i]?).getD start

def totalRow (label : V → V → D) (start : V) (tail : List V) : D :=
  sumBefore label (readWalk start tail) (tail.length+1)

/-- Integer voltage rows between every two equal nonfinal projected vertices.
Duplicates and row signs can be normalized by callers. -/
def gapRows [DecidableEq V] (label : V → V → D) (start : V) (tail : List V) : List D :=
  let v := readWalk start tail
  let p := sumBefore label v
  (List.range (tail.length+1)).flatMap fun j =>
    ((List.range j).filter (fun i => decide (v i = v j))).map fun i => p j - p i

/-- Literal certificate interface. The vertex list is start followed by tail
without repeating the start at the end, as in the integer walk certificate. -/
theorem cycle_of_literal [DecidableEq V] (G : SimpleGraph V) (label : V → V → D)
    (antisym : ∀ u v, label v u = -label u v) (φ : D →+ A)
    (start : V) (tail : List V) (hlen : 3 ≤ tail.length+1)
    (edges : ∀ i < tail.length+1, G.Adj (readWalk start tail i) (readWalk start tail (i+1)))
    (total : φ (totalRow label start tail) = 0)
    (gaps : ∀ d ∈ gapRows label start tail, φ d ≠ 0) :
    ∃ (x : V × A) (c : (cover G label antisym φ).Walk x x),
      c.IsCycle ∧ c.length = tail.length+1 := by
  let v := readWalk start tail
  let p := sumBefore label v
  apply cycle_of_prefixes G label antisym φ hlen v p
  · intro i hi
    exact ⟨edges i hi, rfl⟩
  · simp [v, readWalk]
  · simpa only [p, v, sumBefore, sub_zero, totalRow] using total
  · intro i j lt bound same
    apply gaps
    apply List.mem_flatMap.mpr
    refine ⟨j, List.mem_range.mpr bound, List.mem_map.mpr ⟨i, ?_, rfl⟩⟩
    exact List.mem_filter.mpr ⟨List.mem_range.mpr lt, decide_eq_true same⟩

/-- The signed count of one orientation of each specified cotree edge. -/
def cotreeLabel [DecidableEq V] {r : Nat} (chord : Fin r → V × V)
    (u v : V) (i : Fin r) : ℤ :=
  (if (u,v) = chord i then 1 else 0) - (if (v,u) = chord i then 1 else 0)

theorem cotreeLabel_antisym [DecidableEq V] {r : Nat} (chord : Fin r → V × V)
    (u v : V) : cotreeLabel chord v u = -cotreeLabel chord u v := by
  funext i
  exact (neg_sub _ _).symm

namespace H7B

def edges : List (Nat × Nat) :=
  [(0, 3), (0, 6), (1, 4), (1, 6), (2, 5), (2, 6), (3, 4), (3, 5), (4, 5)]

def base : SimpleGraph (Fin 7) :=
  SimpleGraph.fromRel fun u v => (u.val,v.val) ∈ edges

instance : DecidableRel base.Adj := fun u v =>
  inferInstanceAs (Decidable (u ≠ v ∧ ((u.val,v.val) ∈ edges ∨ (v.val,u.val) ∈ edges)))

/-- Coordinate order used in the Erdős 64 integer certificate. -/
def chord (i : Fin 3) : Fin 7 × Fin 7 :=
  match i.val with
  | 0 => (3,4)
  | 1 => (3,5)
  | _ => (4,5)

abbrev Row := Fin 3 → ℤ

abbrev graph (φ : Row →+ A) : SimpleGraph (Fin 7 × A) :=
  cover base (cotreeLabel chord) (cotreeLabel_antisym chord) φ

end H7B
end AbelianVoltage
