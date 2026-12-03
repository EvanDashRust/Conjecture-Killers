import Std

namespace Erdos64.HexTheta

set_option linter.unusedSimpArgs false

universe u v

/-- The three colors are partial matchings. Parallel edges of distinct colors are allowed. -/
structure Matchings (X : Type u) (Y : Type v) where
  adj : Fin 3 → X → Y → Prop
  fromX : ∀ {c x y z}, adj c x y → adj c x z → y = z
  fromY : ∀ {c x y z}, adj c x y → adj c z y → x = z

variable {X : Type u} {Y : Type v} (G : Matchings X Y)

private theorem moveY {c x x' y y'} (h : G.adj c x y) (k : G.adj c x' y')
    (e : x = x') : y = y' := by
  cases e
  exact G.fromX h k

private theorem moveX {c x x' y y'} (h : G.adj c x y) (k : G.adj c x' y')
    (e : y = y') : x = x' := by
  cases e
  exact G.fromY h k

private theorem transport {c x x' y y'} (h : G.adj c x y)
    (e : x = x') (f : y = y') : G.adj c x' y' := by
  cases e
  cases f
  exact h

/-- Two labeled steps at a time, the visited row and column recorded once. -/
inductive Trace : X → List (X × Y) → X → Prop where
  | nil (x : X) : Trace x [] x
  | step {x y x' tail z} {a b : Fin 3} (different : a ≠ b)
      (incoming : G.adj a x y) (outgoing : G.adj b x' y)
      (rest : Trace x' tail z) : Trace x ((x,y) :: tail) z

/-- A simple alternating closed circuit of 2, 4, 8 or 16 edges.
For two edges the two colors must be distinct, as required by Trace.step. -/
def HasCircuitOf (allowed : List Nat) : Prop :=
  ∃ x pairs, Trace G x pairs x ∧ (pairs.map Prod.fst).Nodup ∧
    (pairs.map Prod.snd).Nodup ∧ pairs.length ∈ allowed

abbrev HasShortCircuit := HasCircuitOf G [1,2,4,8]
abbrev HasSmallerCircuit := HasCircuitOf G [1,2,4]

private theorem short_of_smaller (h : HasSmallerCircuit G) : HasShortCircuit G := by
  obtain ⟨x, pairs, walk, rows, cols, len⟩ := h
  exact ⟨x, pairs, walk, rows, cols, List.mem_append_left [8] len⟩

/-- An arbitrary colored homomorphic placement of the (1,5,11) theta.
The sixteen named sites need not be distinct. -/
structure Placement where
  x0 : X
  x1 : X
  x2 : X
  x3 : X
  x4 : X
  x5 : X
  x6 : X
  x7 : X
  y0 : Y
  y1 : Y
  y2 : Y
  y3 : Y
  y4 : Y
  y5 : Y
  y6 : Y
  y7 : Y
  e0 : G.adj 1 x0 y3
  e1 : G.adj 0 x4 y3
  e2 : G.adj 1 x4 y6
  e3 : G.adj 0 x7 y6
  e4 : G.adj 2 x7 y7
  e5 : G.adj 1 x5 y7
  e6 : G.adj 2 x5 y4
  e7 : G.adj 0 x6 y4
  e8 : G.adj 2 x6 y5
  e9 : G.adj 1 x3 y5
  e10 : G.adj 0 x3 y2
  e11 : G.adj 2 x2 y2
  e12 : G.adj 0 x2 y1
  e13 : G.adj 2 x1 y1
  e14 : G.adj 0 x1 y0
  e15 : G.adj 2 x0 y0
  e16 : G.adj 1 x2 y4

variable (T : Placement G)
include T

/-- All eight sites on each side have distinct images. -/
def InjectivePlacement : Prop := [T.x0, T.x4, T.x7, T.x5, T.x6, T.x3, T.x2, T.x1].Nodup ∧ [T.y3, T.y6, T.y7, T.y4, T.y5, T.y2, T.y1, T.y0].Nodup

private def Alternative : Prop := HasSmallerCircuit G ∨ (InjectivePlacement G T ∧ HasShortCircuit G)

private theorem node0 (_h1 : T.x1 = T.x0) (_h2 : T.x2 = T.x0) (_h3 : T.x3 = T.x0) (_h4 : T.x4 = T.x0) (_h5 : T.x5 = T.x0) (_h6 : T.x6 = T.x0) (_h7 : T.x7 = T.x0) (_h9 : T.y1 = T.y0) (_h10 : T.y2 = T.y0) (_h11 : T.y3 = T.y0) (_h12 : T.y4 = T.y0) (_h13 : T.y5 = T.y0) (_h14 : T.y6 = T.y0) (_h15 : T.y7 = T.y0) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y0)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e4 _h7 _h15) (Trace.nil _))
  · simp
  · simp

private theorem node1 (_h1 : T.x1 = T.x0) (_h2 : T.x2 = T.x0) (_h3 : T.x3 = T.x0) (_h5 : T.x5 = T.x4) (_h6 : T.x6 = T.x4) (_h7 : T.x7 = T.x0) (_h9 : T.y1 = T.y0) (_h10 : T.y2 = T.y0) (_h12 : T.y4 = T.y3) (_h13 : T.y5 = T.y3) (_h14 : T.y6 = T.y0) (_h15 : T.y7 = T.y0) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y0)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e3 _h7 _h14) (transport G T.e4 _h7 _h15) (Trace.nil _))
  · simp
  · simp

private theorem node2 (_h1 : T.x1 = T.x0) (_h2 : T.x2 = T.x0) (_h3 : T.x3 = T.x0) (_h5 : T.x5 = T.x4) (_h6 : T.x6 = T.x4) (_h9 : T.y1 = T.y0) (_h10 : T.y2 = T.y0) (_h12 : T.y4 = T.y3) (_h13 : T.y5 = T.y3) (_h15 : T.y7 = T.y6) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y0)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e10 _h3 _h10) (transport G T.e11 _h2 _h10) (Trace.nil _))
  · simp
  · simp

private theorem node3 (_h2 : T.x2 = T.x0) (_h3 : T.x3 = T.x1) (_h4 : T.x4 = T.x0) (_h5 : T.x5 = T.x1) (_h6 : T.x6 = T.x0) (_h7 : T.x7 = T.x0) (_h10 : T.y2 = T.y0) (_h11 : T.y3 = T.y1) (_h12 : T.y4 = T.y1) (_h13 : T.y5 = T.y0) (_h14 : T.y6 = T.y1) (_h15 : T.y7 = T.y0) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y1)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e1 _h4 _h11) (transport G T.e0 rfl _h11) (Trace.nil _))
  · simp
  · simp

private theorem node4 (_h2 : T.x2 = T.x0) (_h3 : T.x3 = T.x1) (_h4 : T.x4 = T.x1) (_h5 : T.x5 = T.x0) (_h6 : T.x6 = T.x1) (_h7 : T.x7 = T.x0) (_h10 : T.y2 = T.y0) (_h11 : T.y3 = T.y0) (_h12 : T.y4 = T.y0) (_h13 : T.y5 = T.y1) (_h14 : T.y6 = T.y1) (_h15 : T.y7 = T.y0) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y0)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e4 _h7 _h15) (Trace.nil _))
  · simp
  · simp

private theorem node5 (_h2 : T.x2 = T.x0) (_h3 : T.x3 = T.x1) (_h6 : T.x6 = T.x4) (_h7 : T.x7 = T.x1) (_h10 : T.y2 = T.y0) (_h12 : T.y4 = T.y3) (_h14 : T.y6 = T.y0) (_h15 : T.y7 = T.y1) : Alternative G T := by
  classical
  by_cases test0_4 : T.x0 = T.x4
  · have z0 : T.y3 = T.y6 := moveY G T.e0 T.e2 test0_4
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 z0
    have z2 : T.y3 = T.y1 := moveY G T.e1 T.e12 (Eq.trans (Eq.symm test0_4) (Eq.symm _h2))
    have z3 : T.x4 = T.x5 := moveX G T.e2 T.e5 (Eq.trans (Eq.trans (Eq.symm z0) z2) (Eq.symm _h15))
    have z4 : T.y6 = T.y5 := moveY G T.e2 T.e9 (Eq.trans (Eq.trans z1 _h7) (Eq.symm _h3))
    exact node0 G T (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z1)) (Eq.symm test0_4)) _h2 (Eq.trans (Eq.trans (Eq.trans _h3 (Eq.symm _h7)) (Eq.symm z1)) (Eq.symm test0_4)) (Eq.symm test0_4) (Eq.trans (Eq.symm z3) (Eq.symm test0_4)) (Eq.trans _h6 (Eq.symm test0_4)) (Eq.trans (Eq.symm z1) (Eq.symm test0_4)) (Eq.trans (Eq.trans (Eq.symm z2) z0) _h14) _h10 (Eq.trans z0 _h14) (Eq.trans (Eq.trans _h12 z0) _h14) (Eq.trans (Eq.symm z4) _h14) _h14 (Eq.trans (Eq.trans (Eq.trans _h15 (Eq.symm z2)) z0) _h14)
  by_cases test11_8 : T.y3 = T.y0
  · have z0 : T.x0 = T.x4 := moveX G T.e0 T.e2 (Eq.trans test11_8 (Eq.symm _h14))
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 (Eq.trans test11_8 (Eq.symm _h14))
    have z2 : T.y3 = T.y1 := moveY G T.e1 T.e12 (Eq.trans (Eq.symm z0) (Eq.symm _h2))
    have z3 : T.x4 = T.x5 := moveX G T.e2 T.e5 (Eq.trans (Eq.trans (Eq.trans _h14 (Eq.symm test11_8)) z2) (Eq.symm _h15))
    have z4 : T.y6 = T.y5 := moveY G T.e2 T.e9 (Eq.trans (Eq.trans z1 _h7) (Eq.symm _h3))
    exact node0 G T (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z1)) (Eq.symm z0)) _h2 (Eq.trans (Eq.trans (Eq.trans _h3 (Eq.symm _h7)) (Eq.symm z1)) (Eq.symm z0)) (Eq.symm z0) (Eq.trans (Eq.symm z3) (Eq.symm z0)) (Eq.trans _h6 (Eq.symm z0)) (Eq.trans (Eq.symm z1) (Eq.symm z0)) (Eq.trans (Eq.symm z2) test11_8) _h10 test11_8 (Eq.trans _h12 test11_8) (Eq.trans (Eq.symm z4) _h14) _h14 (Eq.trans (Eq.trans _h15 (Eq.symm z2)) test11_8)
  left
  refine ⟨T.x0, [(T.x0, T.y3), (T.x4, T.y0)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 0) (transport G T.e0 rfl rfl) (transport G T.e1 rfl rfl) (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e2 rfl _h14) (transport G T.e11 _h2 _h10) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node6 (_h2 : T.x2 = T.x0) (_h3 : T.x3 = T.x1) (_h6 : T.x6 = T.x4) (_h10 : T.y2 = T.y0) (_h12 : T.y4 = T.y3) : Alternative G T := by
  classical
  by_cases test0_1 : T.x0 = T.x1
  · have z0 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans test0_1 (Eq.symm _h3))
    have z1 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans _h12 z0)
    have z2 : T.y2 = T.y1 := moveY G T.e10 T.e12 (Eq.trans (Eq.trans _h3 (Eq.symm test0_1)) (Eq.symm _h2))
    have z3 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans (Eq.symm _h6) (Eq.symm z1))
    exact node2 G T (Eq.symm test0_1) _h2 (Eq.trans _h3 (Eq.symm test0_1)) (Eq.trans z1 _h6) _h6 (Eq.trans (Eq.symm z2) _h10) _h10 _h12 (Eq.symm z0) (Eq.symm z3)
  by_cases test9_8 : T.y1 = T.y0
  · have z0 : T.x3 = T.x2 := moveX G T.e10 T.e12 (Eq.trans _h10 (Eq.symm test9_8))
    have z1 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.symm _h2) (Eq.symm z0))
    have z2 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans _h12 z1)
    have z3 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans (Eq.symm _h6) (Eq.symm z2))
    exact node2 G T (Eq.trans (Eq.trans (Eq.symm _h3) z0) _h2) _h2 (Eq.trans z0 _h2) (Eq.trans z2 _h6) _h6 test9_8 _h10 _h12 (Eq.symm z1) (Eq.symm z3)
  left
  refine ⟨T.x0, [(T.x0, T.y1), (T.x1, T.y0)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e12 _h2 rfl) (transport G T.e13 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e10 _h3 _h10) (transport G T.e11 _h2 _h10) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node7 (_h3 : T.x3 = T.x0) (_h4 : T.x4 = T.x0) (_h5 : T.x5 = T.x1) (_h6 : T.x6 = T.x2) (_h7 : T.x7 = T.x0) (_h11 : T.y3 = T.y2) (_h12 : T.y4 = T.y1) (_h13 : T.y5 = T.y2) (_h14 : T.y6 = T.y2) (_h15 : T.y7 = T.y0) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y2)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e1 _h4 _h11) (transport G T.e0 rfl _h11) (Trace.nil _))
  · simp
  · simp

private theorem node8 (_h3 : T.x3 = T.x0) (_h4 : T.x4 = T.x1) (_h5 : T.x5 = T.x2) (_h6 : T.x6 = T.x0) (_h7 : T.x7 = T.x2) (_h11 : T.y3 = T.y0) (_h12 : T.y4 = T.y2) (_h13 : T.y5 = T.y0) (_h14 : T.y6 = T.y1) (_h15 : T.y7 = T.y2) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y0)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e8 _h6 _h13) (Trace.nil _))
  · simp
  · simp

private theorem node9 (_h3 : T.x3 = T.x0) (_h4 : T.x4 = T.x2) (_h5 : T.x5 = T.x0) (_h6 : T.x6 = T.x1) (_h7 : T.x7 = T.x1) (_h11 : T.y3 = T.y1) (_h12 : T.y4 = T.y0) (_h13 : T.y5 = T.y1) (_h14 : T.y6 = T.y0) (_h15 : T.y7 = T.y1) : Alternative G T := by
  classical
  by_cases test0_1 : T.x0 = T.x1
  · have z0 : T.y6 = T.y2 := moveY G T.e3 T.e10 (Eq.trans (Eq.trans _h7 (Eq.symm test0_1)) (Eq.symm _h3))
    have z1 : T.y7 = T.y4 := moveY G T.e4 T.e6 (Eq.trans (Eq.trans _h7 (Eq.symm test0_1)) (Eq.symm _h5))
    have z2 : T.x7 = T.x2 := moveX G T.e4 T.e11 (Eq.trans (Eq.trans (Eq.trans z1 _h12) (Eq.symm _h14)) z0)
    exact node0 G T (Eq.symm test0_1) (Eq.trans (Eq.trans (Eq.symm z2) _h7) (Eq.symm test0_1)) _h3 (Eq.trans (Eq.trans (Eq.trans _h4 (Eq.symm z2)) _h7) (Eq.symm test0_1)) _h5 (Eq.trans _h6 (Eq.symm test0_1)) (Eq.trans _h7 (Eq.symm test0_1)) (Eq.trans (Eq.trans (Eq.symm _h15) z1) _h12) (Eq.trans (Eq.symm z0) _h14) (Eq.trans (Eq.trans (Eq.trans _h11 (Eq.symm _h15)) z1) _h12) _h12 (Eq.trans (Eq.trans (Eq.trans _h13 (Eq.symm _h15)) z1) _h12) _h14 (Eq.trans z1 _h12)
  by_cases test9_8 : T.y1 = T.y0
  · have z0 : T.x0 = T.x4 := moveX G T.e0 T.e2 (Eq.trans (Eq.trans _h11 test9_8) (Eq.symm _h14))
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 (Eq.trans (Eq.trans _h11 test9_8) (Eq.symm _h14))
    have z2 : T.y3 = T.y2 := moveY G T.e1 T.e10 (Eq.trans (Eq.symm z0) (Eq.symm _h3))
    exact node0 G T (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z1)) (Eq.symm z0)) (Eq.trans (Eq.symm _h4) (Eq.symm z0)) _h3 (Eq.symm z0) _h5 (Eq.trans (Eq.trans (Eq.trans _h6 (Eq.symm _h7)) (Eq.symm z1)) (Eq.symm z0)) (Eq.trans (Eq.symm z1) (Eq.symm z0)) test9_8 (Eq.trans (Eq.trans (Eq.symm z2) _h11) test9_8) (Eq.trans _h11 test9_8) _h12 (Eq.trans _h13 test9_8) _h14 (Eq.trans _h15 test9_8)
  left
  refine ⟨T.x0, [(T.x0, T.y1), (T.x1, T.y0)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e4 _h7 _h15) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e3 _h7 _h14) (transport G T.e6 _h5 _h12) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node10 (_h3 : T.x3 = T.x0) (_h13 : T.y5 = T.y3) : Alternative G T := by
  classical
  by_cases test0_6 : T.x0 = T.x6
  · have z0 : T.y4 = T.y2 := moveY G T.e7 T.e10 (Eq.trans (Eq.symm test0_6) (Eq.symm _h3))
    have z1 : T.y5 = T.y0 := moveY G T.e8 T.e15 (Eq.symm test0_6)
    have z2 : T.x4 = T.x1 := moveX G T.e1 T.e14 (Eq.trans (Eq.symm _h13) z1)
    have z3 : T.x5 = T.x2 := moveX G T.e6 T.e11 z0
    have z4 : T.y7 = T.y4 := moveY G T.e5 T.e16 z3
    have z5 : T.x7 = T.x5 := moveX G T.e4 T.e6 z4
    have z6 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans z5 z3)
    exact node8 G T _h3 z2 z3 (Eq.symm test0_6) (Eq.trans z5 z3) (Eq.trans (Eq.symm _h13) z1) z0 z1 z6 (Eq.trans z4 z0)
  by_cases test0_2 : T.x0 = T.x2
  · have z0 : T.y3 = T.y4 := moveY G T.e0 T.e16 test0_2
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 z0
    have z2 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z0) (Eq.symm _h13))
    have z3 : T.y2 = T.y1 := moveY G T.e10 T.e12 (Eq.trans _h3 test0_2)
    have z4 : T.x2 = T.x1 := moveX G T.e11 T.e13 z3
    have z5 : T.y2 = T.y0 := moveY G T.e11 T.e15 (Eq.symm test0_2)
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z1 (Eq.symm z2))
    exact node2 G T (Eq.trans (Eq.symm z4) (Eq.symm test0_2)) (Eq.symm test0_2) _h3 (Eq.trans z2 (Eq.symm z1)) (Eq.symm z1) (Eq.trans (Eq.symm z3) z5) z5 (Eq.symm z0) _h13 (Eq.symm z6)
  by_cases test0_1 : T.x0 = T.x1
  · have z0 : T.y2 = T.y0 := moveY G T.e10 T.e14 (Eq.trans _h3 test0_1)
    have z1 : T.x2 = T.x0 := moveX G T.e11 T.e15 z0
    have z2 : T.y1 = T.y0 := moveY G T.e12 T.e14 (Eq.trans z1 test0_1)
    have z3 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.symm z1)
    have z4 : T.x4 = T.x6 := moveX G T.e1 T.e7 z3
    have z5 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z3) (Eq.symm _h13))
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z4 (Eq.symm z5))
    exact node2 G T (Eq.symm test0_1) z1 _h3 (Eq.trans z5 (Eq.symm z4)) (Eq.symm z4) z2 z0 (Eq.symm z3) _h13 (Eq.symm z6)
  by_cases test11_12 : T.y3 = T.y4
  · have z0 : T.x0 = T.x2 := moveX G T.e0 T.e16 test11_12
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 test11_12
    have z2 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm test11_12) (Eq.symm _h13))
    have z3 : T.y2 = T.y1 := moveY G T.e10 T.e12 (Eq.trans _h3 z0)
    have z4 : T.x2 = T.x1 := moveX G T.e11 T.e13 z3
    have z5 : T.y2 = T.y0 := moveY G T.e11 T.e15 (Eq.symm z0)
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z1 (Eq.symm z2))
    exact node2 G T (Eq.trans (Eq.symm z4) (Eq.symm z0)) (Eq.symm z0) _h3 (Eq.trans z2 (Eq.symm z1)) (Eq.symm z1) (Eq.trans (Eq.symm z3) z5) z5 (Eq.symm test11_12) _h13 (Eq.symm z6)
  by_cases test11_9 : T.y3 = T.y1
  · have z0 : T.x4 = T.x2 := moveX G T.e1 T.e12 test11_9
    have z1 : T.y6 = T.y4 := moveY G T.e2 T.e16 z0
    have z2 : T.x7 = T.x6 := moveX G T.e3 T.e7 z1
    have z3 : T.y7 = T.y5 := moveY G T.e4 T.e8 z2
    have z4 : T.x7 = T.x1 := moveX G T.e4 T.e13 (Eq.trans (Eq.trans z3 _h13) test11_9)
    have z5 : T.x5 = T.x3 := moveX G T.e5 T.e9 z3
    have z6 : T.y4 = T.y0 := moveY G T.e6 T.e15 (Eq.trans z5 _h3)
    exact node9 G T _h3 z0 (Eq.trans z5 _h3) (Eq.trans (Eq.symm z2) z4) z4 test11_9 z6 (Eq.trans _h13 test11_9) (Eq.trans z1 z6) (Eq.trans (Eq.trans z3 _h13) test11_9)
  by_cases test11_8 : T.y3 = T.y0
  · have z0 : T.x4 = T.x1 := moveX G T.e1 T.e14 test11_8
    have z1 : T.x6 = T.x0 := moveX G T.e8 T.e15 (Eq.trans _h13 test11_8)
    have z2 : T.y4 = T.y2 := moveY G T.e7 T.e10 (Eq.trans z1 (Eq.symm _h3))
    have z3 : T.x5 = T.x2 := moveX G T.e6 T.e11 z2
    have z4 : T.y7 = T.y4 := moveY G T.e5 T.e16 z3
    have z5 : T.x7 = T.x5 := moveX G T.e4 T.e6 z4
    have z6 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans z5 z3)
    exact node8 G T _h3 z0 z3 z1 (Eq.trans z5 z3) test11_8 z2 (Eq.trans _h13 test11_8) z6 (Eq.trans z4 z2)
  by_cases test6_2 : T.x6 = T.x2
  · have z0 : T.y4 = T.y1 := moveY G T.e7 T.e12 test6_2
    have z1 : T.y5 = T.y2 := moveY G T.e8 T.e11 test6_2
    have z2 : T.x4 = T.x3 := moveX G T.e1 T.e10 (Eq.trans (Eq.symm _h13) z1)
    have z3 : T.y6 = T.y5 := moveY G T.e2 T.e9 z2
    have z4 : T.x7 = T.x3 := moveX G T.e3 T.e10 (Eq.trans z3 z1)
    have z5 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans z4 _h3)
    have z6 : T.x5 = T.x1 := moveX G T.e6 T.e13 z0
    exact node7 G T _h3 (Eq.trans z2 _h3) z6 test6_2 (Eq.trans z4 _h3) (Eq.trans (Eq.symm _h13) z1) z0 z1 (Eq.trans z3 z1) z5
  by_cases test6_1 : T.x6 = T.x1
  · have z0 : T.y4 = T.y0 := moveY G T.e7 T.e14 test6_1
    have z1 : T.y5 = T.y1 := moveY G T.e8 T.e13 test6_1
    have z2 : T.x4 = T.x2 := moveX G T.e1 T.e12 (Eq.trans (Eq.symm _h13) z1)
    have z3 : T.y6 = T.y4 := moveY G T.e2 T.e16 z2
    have z4 : T.x7 = T.x6 := moveX G T.e3 T.e7 z3
    have z5 : T.y7 = T.y5 := moveY G T.e4 T.e8 z4
    have z6 : T.x5 = T.x3 := moveX G T.e5 T.e9 z5
    exact node9 G T _h3 z2 (Eq.trans z6 _h3) test6_1 (Eq.trans z4 test6_1) (Eq.trans (Eq.symm _h13) z1) z0 z1 (Eq.trans z3 z0) (Eq.trans z5 z1)
  by_cases test12_9 : T.y4 = T.y1
  · have z0 : T.x5 = T.x1 := moveX G T.e6 T.e13 test12_9
    have z1 : T.x6 = T.x2 := moveX G T.e7 T.e12 test12_9
    have z2 : T.y5 = T.y2 := moveY G T.e8 T.e11 z1
    have z3 : T.x4 = T.x3 := moveX G T.e1 T.e10 (Eq.trans (Eq.symm _h13) z2)
    have z4 : T.y6 = T.y5 := moveY G T.e2 T.e9 z3
    have z5 : T.x7 = T.x3 := moveX G T.e3 T.e10 (Eq.trans z4 z2)
    have z6 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans z5 _h3)
    exact node7 G T _h3 (Eq.trans z3 _h3) z0 z1 (Eq.trans z5 _h3) (Eq.trans (Eq.symm _h13) z2) test12_9 z2 (Eq.trans z4 z2) z6
  by_cases test12_8 : T.y4 = T.y0
  · have z0 : T.x5 = T.x0 := moveX G T.e6 T.e15 test12_8
    have z1 : T.x6 = T.x1 := moveX G T.e7 T.e14 test12_8
    have z2 : T.y5 = T.y1 := moveY G T.e8 T.e13 z1
    have z3 : T.y3 = T.y7 := moveY G T.e0 T.e5 (Eq.symm z0)
    have z4 : T.x4 = T.x2 := moveX G T.e1 T.e12 (Eq.trans (Eq.symm _h13) z2)
    have z5 : T.y6 = T.y4 := moveY G T.e2 T.e16 z4
    have z6 : T.x7 = T.x6 := moveX G T.e3 T.e7 z5
    exact node9 G T _h3 z4 z0 z1 (Eq.trans z6 z1) (Eq.trans (Eq.symm _h13) z2) test12_8 z2 (Eq.trans z5 test12_8) (Eq.trans (Eq.trans (Eq.symm z3) (Eq.symm _h13)) z2)
  by_cases test2_1 : T.x2 = T.x1
  · have z0 : T.y2 = T.y1 := moveY G T.e11 T.e13 test2_1
    have z1 : T.y1 = T.y0 := moveY G T.e12 T.e14 test2_1
    have z2 : T.x1 = T.x0 := moveX G T.e13 T.e15 z1
    have z3 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.symm z2) (Eq.symm test2_1))
    have z4 : T.x4 = T.x6 := moveX G T.e1 T.e7 z3
    have z5 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z3) (Eq.symm _h13))
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z4 (Eq.symm z5))
    exact node2 G T z2 (Eq.trans test2_1 z2) _h3 (Eq.trans z5 (Eq.symm z4)) (Eq.symm z4) z1 (Eq.trans z0 z1) (Eq.symm z3) _h13 (Eq.symm z6)
  by_cases test9_8 : T.y1 = T.y0
  · have z0 : T.x2 = T.x1 := moveX G T.e12 T.e14 test9_8
    have z1 : T.x1 = T.x0 := moveX G T.e13 T.e15 test9_8
    have z2 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.symm z1) (Eq.symm z0))
    have z3 : T.x4 = T.x6 := moveX G T.e1 T.e7 z2
    have z4 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z2) (Eq.symm _h13))
    have z5 : T.y2 = T.y1 := moveY G T.e10 T.e12 (Eq.trans (Eq.trans _h3 (Eq.symm z1)) (Eq.symm z0))
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z3 (Eq.symm z4))
    exact node2 G T z1 (Eq.trans z0 z1) _h3 (Eq.trans z4 (Eq.symm z3)) (Eq.symm z3) test9_8 (Eq.trans z5 test9_8) (Eq.symm z2) _h13 (Eq.symm z6)
  left
  refine ⟨T.x0, [(T.x0, T.y3), (T.x6, T.y4), (T.x2, T.y1), (T.x1, T.y0)], ?_, ?_, ?_, by change 4 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl rfl) (transport G T.e8 rfl _h13) (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e7 rfl rfl) (transport G T.e16 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e12 rfl rfl) (transport G T.e13 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e14 rfl rfl) (transport G T.e15 rfl rfl) (Trace.nil _)))))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node11 (_h4 : T.x4 = T.x0) (_h7 : T.x7 = T.x0) (_h14 : T.y6 = T.y3) (_h15 : T.y7 = T.y0) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y3)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e1 _h4 rfl) (transport G T.e0 rfl rfl) (Trace.nil _))
  · simp
  · simp

private theorem node12 (_h4 : T.x4 = T.x1) (_h7 : T.x7 = T.x3) (_h11 : T.y3 = T.y0) (_h14 : T.y6 = T.y2) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y0)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e15 rfl rfl) (Trace.nil _))
  · simp
  · simp

private theorem node13 (_h4 : T.x4 = T.x1) (_h11 : T.y3 = T.y0) : Alternative G T := by
  classical
  left
  refine ⟨T.x0, [(T.x0, T.y0)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e15 rfl rfl) (Trace.nil _))
  · simp
  · simp

private theorem node14 (_h4 : T.x4 = T.x2) (_h5 : T.x5 = T.x3) (_h6 : T.x6 = T.x0) (_h7 : T.x7 = T.x0) (_h11 : T.y3 = T.y1) (_h13 : T.y5 = T.y0) (_h14 : T.y6 = T.y4) (_h15 : T.y7 = T.y0) : Alternative G T := by
  classical
  by_cases test0_1 : T.x0 = T.x1
  · have z0 : T.y6 = T.y0 := moveY G T.e3 T.e14 (Eq.trans _h7 test0_1)
    have z1 : T.x7 = T.x5 := moveX G T.e4 T.e6 (Eq.trans (Eq.trans _h15 (Eq.symm z0)) _h14)
    have z2 : T.y7 = T.y1 := moveY G T.e4 T.e13 (Eq.trans _h7 test0_1)
    have z3 : T.x5 = T.x2 := moveX G T.e5 T.e16 (Eq.trans (Eq.trans _h15 (Eq.symm z0)) _h14)
    have z4 : T.y4 = T.y2 := moveY G T.e6 T.e11 z3
    exact node0 G T (Eq.symm test0_1) (Eq.trans (Eq.trans (Eq.symm z3) (Eq.symm z1)) _h7) (Eq.trans (Eq.trans (Eq.symm _h5) (Eq.symm z1)) _h7) (Eq.trans (Eq.trans (Eq.trans _h4 (Eq.symm z3)) (Eq.symm z1)) _h7) (Eq.trans (Eq.symm z1) _h7) _h6 _h7 (Eq.trans (Eq.symm z2) _h15) (Eq.trans (Eq.trans (Eq.symm z4) (Eq.symm _h14)) z0) (Eq.trans (Eq.trans _h11 (Eq.symm z2)) _h15) (Eq.trans (Eq.symm _h14) z0) _h13 z0 _h15
  by_cases test9_8 : T.y1 = T.y0
  · have z0 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.trans (Eq.trans _h11 test9_8) (Eq.symm _h15))
    have z1 : T.x4 = T.x1 := moveX G T.e1 T.e14 (Eq.trans _h11 test9_8)
    have z2 : T.y6 = T.y2 := moveY G T.e3 T.e10 (Eq.trans (Eq.trans _h7 z0) _h5)
    have z3 : T.y7 = T.y4 := moveY G T.e4 T.e6 (Eq.trans _h7 z0)
    have z4 : T.x7 = T.x2 := moveX G T.e4 T.e11 (Eq.trans (Eq.trans z3 (Eq.symm _h14)) z2)
    exact node0 G T (Eq.trans (Eq.trans (Eq.trans (Eq.symm z1) _h4) (Eq.symm z4)) _h7) (Eq.trans (Eq.symm z4) _h7) (Eq.trans (Eq.symm _h5) (Eq.symm z0)) (Eq.trans (Eq.trans _h4 (Eq.symm z4)) _h7) (Eq.symm z0) _h6 _h7 test9_8 (Eq.trans (Eq.trans (Eq.trans (Eq.symm z2) _h14) (Eq.symm z3)) _h15) (Eq.trans _h11 test9_8) (Eq.trans (Eq.symm z3) _h15) _h13 (Eq.trans (Eq.trans _h14 (Eq.symm z3)) _h15) _h15
  left
  refine ⟨T.x0, [(T.x0, T.y1), (T.x1, T.y0)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e13 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e14 rfl rfl) (transport G T.e4 _h7 _h15) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node15 (_h4 : T.x4 = T.x2) (_h5 : T.x5 = T.x3) (_h7 : T.x7 = T.x6) (_h11 : T.y3 = T.y1) (_h14 : T.y6 = T.y4) (_h15 : T.y7 = T.y5) : Alternative G T := by
  classical
  by_cases test0_1 : T.x0 = T.x1
  · have z0 : T.y1 = T.y0 := moveY G T.e13 T.e15 (Eq.symm test0_1)
    have z1 : T.x4 = T.x1 := moveX G T.e1 T.e14 (Eq.trans _h11 z0)
    have z2 : T.y2 = T.y1 := moveY G T.e11 T.e13 (Eq.trans (Eq.symm _h4) z1)
    have z3 : T.y3 = T.y6 := moveY G T.e0 T.e2 (Eq.trans test0_1 (Eq.symm z1))
    have z4 : T.x4 = T.x7 := moveX G T.e1 T.e3 z3
    have z5 : T.x4 = T.x3 := moveX G T.e1 T.e10 (Eq.trans _h11 (Eq.symm z2))
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z5 (Eq.symm _h5))
    exact node0 G T (Eq.symm test0_1) (Eq.trans (Eq.trans (Eq.symm _h4) z1) (Eq.symm test0_1)) (Eq.trans (Eq.trans (Eq.symm z5) z1) (Eq.symm test0_1)) (Eq.trans z1 (Eq.symm test0_1)) (Eq.trans (Eq.trans (Eq.trans _h5 (Eq.symm z5)) z1) (Eq.symm test0_1)) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z4)) z1) (Eq.symm test0_1)) (Eq.trans (Eq.trans (Eq.symm z4) z1) (Eq.symm test0_1)) z0 (Eq.trans z2 z0) (Eq.trans _h11 z0) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h14) (Eq.symm z3)) _h11) z0) (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h15) (Eq.symm z6)) (Eq.symm z3)) _h11) z0) (Eq.trans (Eq.trans (Eq.symm z3) _h11) z0) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z6) (Eq.symm z3)) _h11) z0)
  by_cases test9_8 : T.y1 = T.y0
  · have z0 : T.x4 = T.x1 := moveX G T.e1 T.e14 (Eq.trans _h11 test9_8)
    have z1 : T.y2 = T.y1 := moveY G T.e11 T.e13 (Eq.trans (Eq.symm _h4) z0)
    have z2 : T.x2 = T.x0 := moveX G T.e11 T.e15 (Eq.trans z1 test9_8)
    have z3 : T.y3 = T.y6 := moveY G T.e0 T.e2 (Eq.trans (Eq.symm z2) (Eq.symm _h4))
    have z4 : T.x4 = T.x7 := moveX G T.e1 T.e3 z3
    have z5 : T.x4 = T.x3 := moveX G T.e1 T.e10 (Eq.trans _h11 (Eq.symm z1))
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z5 (Eq.symm _h5))
    exact node0 G T (Eq.trans (Eq.trans (Eq.symm z0) _h4) z2) z2 (Eq.trans (Eq.trans (Eq.symm z5) _h4) z2) (Eq.trans _h4 z2) (Eq.trans (Eq.trans (Eq.trans _h5 (Eq.symm z5)) _h4) z2) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z4)) _h4) z2) (Eq.trans (Eq.trans (Eq.symm z4) _h4) z2) test9_8 (Eq.trans z1 test9_8) (Eq.trans _h11 test9_8) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h14) (Eq.symm z3)) _h11) test9_8) (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h15) (Eq.symm z6)) (Eq.symm z3)) _h11) test9_8) (Eq.trans (Eq.trans (Eq.symm z3) _h11) test9_8) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z6) (Eq.symm z3)) _h11) test9_8)
  left
  refine ⟨T.x0, [(T.x0, T.y1), (T.x1, T.y0)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e13 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e14 rfl rfl) (transport G T.e15 rfl rfl) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node16 (_h4 : T.x4 = T.x3) (_h5 : T.x5 = T.x0) (_h6 : T.x6 = T.x1) (_h7 : T.x7 = T.x2) (_h11 : T.y3 = T.y2) (_h12 : T.y4 = T.y0) (_h13 : T.y5 = T.y1) (_h14 : T.y6 = T.y1) (_h15 : T.y7 = T.y2) : Alternative G T := by
  classical
  by_cases test0_2 : T.x0 = T.x2
  · have z0 : T.y3 = T.y4 := moveY G T.e0 T.e16 test0_2
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 z0
    exact node4 G T (Eq.symm test0_2) (Eq.trans (Eq.trans (Eq.symm _h4) z1) _h6) (Eq.trans z1 _h6) _h5 _h6 (Eq.trans _h7 (Eq.symm test0_2)) (Eq.trans (Eq.trans (Eq.symm _h11) z0) _h12) (Eq.trans z0 _h12) _h12 _h13 _h14 (Eq.trans (Eq.trans (Eq.trans _h15 (Eq.symm _h11)) z0) _h12)
  by_cases test10_8 : T.y2 = T.y0
  · have z0 : T.x0 = T.x2 := moveX G T.e0 T.e16 (Eq.trans (Eq.trans _h11 test10_8) (Eq.symm _h12))
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans (Eq.trans _h11 test10_8) (Eq.symm _h12))
    exact node4 G T (Eq.symm z0) (Eq.trans (Eq.trans (Eq.symm _h4) z1) _h6) (Eq.trans z1 _h6) _h5 _h6 (Eq.trans _h7 (Eq.symm z0)) test10_8 (Eq.trans _h11 test10_8) _h12 _h13 _h14 (Eq.trans _h15 test10_8)
  left
  refine ⟨T.x0, [(T.x0, T.y2), (T.x2, T.y0)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e0 rfl _h11) (transport G T.e4 _h7 _h15) (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e16 rfl _h12) (transport G T.e6 _h5 _h12) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node17 (_h4 : T.x4 = T.x3) (_h11 : T.y3 = T.y2) (_h14 : T.y6 = T.y5) : Alternative G T := by
  classical
  by_cases test2_5 : T.x2 = T.x5
  · have z0 : T.y7 = T.y4 := moveY G T.e5 T.e16 (Eq.symm test2_5)
    have z1 : T.y4 = T.y2 := moveY G T.e6 T.e11 (Eq.symm test2_5)
    have z2 : T.x6 = T.x3 := moveX G T.e7 T.e10 z1
    have z3 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.trans (Eq.trans _h11 (Eq.symm z1)) (Eq.symm z0))
    have z4 : T.x7 = T.x5 := moveX G T.e4 T.e6 z0
    have z5 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans z4 (Eq.symm z3))
    have z6 : T.x6 = T.x1 := moveX G T.e7 T.e14 (Eq.trans (Eq.symm z0) z5)
    have z7 : T.y5 = T.y1 := moveY G T.e8 T.e13 z6
    exact node4 G T (Eq.trans test2_5 (Eq.symm z3)) (Eq.trans (Eq.symm z2) z6) (Eq.trans (Eq.trans _h4 (Eq.symm z2)) z6) (Eq.symm z3) z6 (Eq.trans z4 (Eq.symm z3)) (Eq.trans (Eq.trans (Eq.symm z1) (Eq.symm z0)) z5) (Eq.trans (Eq.trans (Eq.trans _h11 (Eq.symm z1)) (Eq.symm z0)) z5) (Eq.trans (Eq.symm z0) z5) z7 (Eq.trans _h14 z7) z5
  by_cases test2_7 : T.x2 = T.x7
  · have z0 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.symm test2_7)
    have z1 : T.y7 = T.y2 := moveY G T.e4 T.e11 (Eq.symm test2_7)
    have z2 : T.x6 = T.x1 := moveX G T.e8 T.e13 (Eq.trans (Eq.symm _h14) z0)
    have z3 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.trans _h11 (Eq.symm z1))
    have z4 : T.y4 = T.y0 := moveY G T.e6 T.e15 (Eq.symm z3)
    exact node16 G T _h4 (Eq.symm z3) z2 (Eq.symm test2_7) _h11 z4 (Eq.trans (Eq.symm _h14) z0) z0 z1
  by_cases test2_3 : T.x2 = T.x3
  · have z0 : T.y3 = T.y1 := moveY G T.e1 T.e12 (Eq.trans _h4 (Eq.symm test2_3))
    have z1 : T.y6 = T.y4 := moveY G T.e2 T.e16 (Eq.trans _h4 (Eq.symm test2_3))
    have z2 : T.x7 = T.x6 := moveX G T.e3 T.e7 z1
    have z3 : T.y7 = T.y5 := moveY G T.e4 T.e8 z2
    have z4 : T.x5 = T.x3 := moveX G T.e5 T.e9 z3
    have z5 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z1) _h14)
    have z6 : T.y4 = T.y2 := moveY G T.e6 T.e11 (Eq.trans z4 (Eq.symm test2_3))
    have z7 : T.x5 = T.x1 := moveX G T.e6 T.e13 (Eq.trans (Eq.trans z6 (Eq.symm _h11)) z0)
    have z8 : T.y4 = T.y0 := moveY G T.e7 T.e14 (Eq.trans (Eq.symm z5) z7)
    have z9 : T.x6 = T.x0 := moveX G T.e8 T.e15 (Eq.trans (Eq.trans (Eq.symm _h14) z1) z8)
    exact node0 G T (Eq.trans (Eq.trans (Eq.symm z7) z5) z9) (Eq.trans (Eq.trans (Eq.trans test2_3 (Eq.symm z4)) z5) z9) (Eq.trans (Eq.trans (Eq.symm z4) z5) z9) (Eq.trans (Eq.trans (Eq.trans _h4 (Eq.symm z4)) z5) z9) (Eq.trans z5 z9) z9 (Eq.trans z2 z9) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z0) _h11) (Eq.symm z6)) z8) (Eq.trans (Eq.symm z6) z8) (Eq.trans (Eq.trans _h11 (Eq.symm z6)) z8) z8 (Eq.trans (Eq.trans (Eq.symm _h14) z1) z8) (Eq.trans z1 z8) (Eq.trans (Eq.trans (Eq.trans z3 (Eq.symm _h14)) z1) z8)
  by_cases test12_15 : T.y4 = T.y7
  · have z0 : T.x7 = T.x5 := moveX G T.e4 T.e6 (Eq.symm test12_15)
    have z1 : T.x5 = T.x2 := moveX G T.e5 T.e16 (Eq.symm test12_15)
    have z2 : T.y4 = T.y2 := moveY G T.e6 T.e11 z1
    have z3 : T.x6 = T.x3 := moveX G T.e7 T.e10 z2
    have z4 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.trans (Eq.trans _h11 (Eq.symm z2)) test12_15)
    have z5 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans z0 z1)
    have z6 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans z0 (Eq.symm z4))
    have z7 : T.x6 = T.x1 := moveX G T.e7 T.e14 (Eq.trans test12_15 z6)
    exact node4 G T (Eq.trans (Eq.symm z1) (Eq.symm z4)) (Eq.trans (Eq.symm z3) z7) (Eq.trans (Eq.trans _h4 (Eq.symm z3)) z7) (Eq.symm z4) z7 (Eq.trans z0 (Eq.symm z4)) (Eq.trans (Eq.trans (Eq.symm z2) test12_15) z6) (Eq.trans (Eq.trans (Eq.trans _h11 (Eq.symm z2)) test12_15) z6) (Eq.trans test12_15 z6) (Eq.trans (Eq.symm _h14) z5) z5 z6
  by_cases test12_13 : T.y4 = T.y5
  · have z0 : T.x4 = T.x2 := moveX G T.e2 T.e16 (Eq.trans _h14 (Eq.symm test12_13))
    have z1 : T.x7 = T.x6 := moveX G T.e3 T.e7 (Eq.trans _h14 (Eq.symm test12_13))
    have z2 : T.y7 = T.y5 := moveY G T.e4 T.e8 z1
    have z3 : T.x5 = T.x3 := moveX G T.e5 T.e9 z2
    have z4 : T.x5 = T.x6 := moveX G T.e6 T.e8 test12_13
    have z5 : T.y4 = T.y2 := moveY G T.e6 T.e11 (Eq.trans (Eq.trans z3 (Eq.symm _h4)) z0)
    have z6 : T.y4 = T.y1 := moveY G T.e7 T.e12 (Eq.trans (Eq.trans (Eq.trans (Eq.symm z4) z3) (Eq.symm _h4)) z0)
    have z7 : T.x6 = T.x1 := moveX G T.e8 T.e13 (Eq.trans (Eq.symm test12_13) z6)
    have z8 : T.y2 = T.y0 := moveY G T.e10 T.e14 (Eq.trans (Eq.trans (Eq.symm z3) z4) z7)
    have z9 : T.x2 = T.x0 := moveX G T.e11 T.e15 z8
    exact node0 G T (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm z7) (Eq.symm z4)) z3) (Eq.symm _h4)) z0) z9) z9 (Eq.trans (Eq.trans (Eq.symm _h4) z0) z9) (Eq.trans z0 z9) (Eq.trans (Eq.trans (Eq.trans z3 (Eq.symm _h4)) z0) z9) (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm z4) z3) (Eq.symm _h4)) z0) z9) (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.trans z1 (Eq.symm z4)) z3) (Eq.symm _h4)) z0) z9) (Eq.trans (Eq.trans (Eq.symm z6) z5) z8) z8 (Eq.trans _h11 z8) (Eq.trans z5 z8) (Eq.trans (Eq.trans (Eq.symm test12_13) z5) z8) (Eq.trans (Eq.trans (Eq.trans _h14 (Eq.symm test12_13)) z5) z8) (Eq.trans (Eq.trans (Eq.trans z2 (Eq.symm test12_13)) z5) z8)
  by_cases test12_10 : T.y4 = T.y2
  · have z0 : T.x0 = T.x2 := moveX G T.e0 T.e16 (Eq.trans _h11 (Eq.symm test12_10))
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans _h11 (Eq.symm test12_10))
    have z2 : T.x5 = T.x2 := moveX G T.e6 T.e11 test12_10
    have z3 : T.y4 = T.y0 := moveY G T.e6 T.e15 (Eq.trans z2 (Eq.symm z0))
    have z4 : T.x6 = T.x1 := moveX G T.e7 T.e14 z3
    have z5 : T.y5 = T.y1 := moveY G T.e8 T.e13 z4
    have z6 : T.y3 = T.y7 := moveY G T.e0 T.e5 (Eq.trans z0 (Eq.symm z2))
    have z7 : T.x7 = T.x2 := moveX G T.e3 T.e12 (Eq.trans _h14 z5)
    exact node4 G T (Eq.symm z0) (Eq.trans (Eq.trans (Eq.symm _h4) z1) z4) (Eq.trans z1 z4) (Eq.trans z2 (Eq.symm z0)) z4 (Eq.trans z7 (Eq.symm z0)) (Eq.trans (Eq.symm test12_10) z3) (Eq.trans (Eq.trans _h11 (Eq.symm test12_10)) z3) z3 z5 (Eq.trans _h14 z5) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z6) _h11) (Eq.symm test12_10)) z3)
  by_cases test5_7 : T.x5 = T.x7
  · have z0 : T.y7 = T.y4 := moveY G T.e4 T.e6 (Eq.symm test5_7)
    have z1 : T.x5 = T.x2 := moveX G T.e5 T.e16 z0
    have z2 : T.y4 = T.y2 := moveY G T.e6 T.e11 z1
    have z3 : T.x6 = T.x3 := moveX G T.e7 T.e10 z2
    have z4 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.trans (Eq.trans _h11 (Eq.symm z2)) (Eq.symm z0))
    have z5 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans (Eq.symm test5_7) z1)
    have z6 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm test5_7) (Eq.symm z4))
    have z7 : T.x6 = T.x1 := moveX G T.e7 T.e14 (Eq.trans (Eq.symm z0) z6)
    exact node4 G T (Eq.trans (Eq.symm z1) (Eq.symm z4)) (Eq.trans (Eq.symm z3) z7) (Eq.trans (Eq.trans _h4 (Eq.symm z3)) z7) (Eq.symm z4) z7 (Eq.trans (Eq.symm test5_7) (Eq.symm z4)) (Eq.trans (Eq.trans (Eq.symm z2) (Eq.symm z0)) z6) (Eq.trans (Eq.trans (Eq.trans _h11 (Eq.symm z2)) (Eq.symm z0)) z6) (Eq.trans (Eq.symm z0) z6) (Eq.trans (Eq.symm _h14) z5) z5 z6
  by_cases test5_3 : T.x5 = T.x3
  · have z0 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans _h4 (Eq.symm test5_3))
    have z1 : T.x7 = T.x6 := moveX G T.e4 T.e8 (Eq.trans (Eq.symm z0) _h14)
    have z2 : T.y6 = T.y4 := moveY G T.e3 T.e7 z1
    have z3 : T.x7 = T.x5 := moveX G T.e4 T.e6 (Eq.trans (Eq.symm z0) z2)
    have z4 : T.x5 = T.x2 := moveX G T.e5 T.e16 (Eq.trans (Eq.symm z0) z2)
    have z5 : T.y4 = T.y2 := moveY G T.e6 T.e11 z4
    have z6 : T.y4 = T.y1 := moveY G T.e7 T.e12 (Eq.trans (Eq.trans (Eq.symm z1) z3) z4)
    have z7 : T.x6 = T.x1 := moveX G T.e8 T.e13 (Eq.trans (Eq.trans (Eq.symm _h14) z2) z6)
    have z8 : T.y2 = T.y0 := moveY G T.e10 T.e14 (Eq.trans (Eq.trans (Eq.trans (Eq.symm test5_3) (Eq.symm z3)) z1) z7)
    have z9 : T.x2 = T.x0 := moveX G T.e11 T.e15 z8
    exact node0 G T (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm z7) (Eq.symm z1)) z3) z4) z9) z9 (Eq.trans (Eq.trans (Eq.symm test5_3) z4) z9) (Eq.trans (Eq.trans (Eq.trans _h4 (Eq.symm test5_3)) z4) z9) (Eq.trans z4 z9) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z1) z3) z4) z9) (Eq.trans (Eq.trans z3 z4) z9) (Eq.trans (Eq.trans (Eq.symm z6) z5) z8) z8 (Eq.trans _h11 z8) (Eq.trans z5 z8) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h14) z2) z5) z8) (Eq.trans (Eq.trans z2 z5) z8) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z0) z2) z5) z8)
  by_cases test15_13 : T.y7 = T.y5
  · have z0 : T.x4 = T.x5 := moveX G T.e2 T.e5 (Eq.trans _h14 (Eq.symm test15_13))
    have z1 : T.x7 = T.x6 := moveX G T.e4 T.e8 test15_13
    have z2 : T.y6 = T.y4 := moveY G T.e3 T.e7 z1
    have z3 : T.x7 = T.x5 := moveX G T.e4 T.e6 (Eq.trans (Eq.trans test15_13 (Eq.symm _h14)) z2)
    have z4 : T.x5 = T.x2 := moveX G T.e5 T.e16 (Eq.trans (Eq.trans test15_13 (Eq.symm _h14)) z2)
    have z5 : T.y4 = T.y2 := moveY G T.e6 T.e11 z4
    have z6 : T.y4 = T.y1 := moveY G T.e7 T.e12 (Eq.trans (Eq.trans (Eq.symm z1) z3) z4)
    have z7 : T.x6 = T.x1 := moveX G T.e8 T.e13 (Eq.trans (Eq.trans (Eq.symm _h14) z2) z6)
    have z8 : T.y2 = T.y0 := moveY G T.e10 T.e14 (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h4) z0) (Eq.symm z3)) z1) z7)
    have z9 : T.x2 = T.x0 := moveX G T.e11 T.e15 z8
    exact node0 G T (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm z7) (Eq.symm z1)) z3) z4) z9) z9 (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h4) z0) z4) z9) (Eq.trans (Eq.trans z0 z4) z9) (Eq.trans z4 z9) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z1) z3) z4) z9) (Eq.trans (Eq.trans z3 z4) z9) (Eq.trans (Eq.trans (Eq.symm z6) z5) z8) z8 (Eq.trans _h11 z8) (Eq.trans z5 z8) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h14) z2) z5) z8) (Eq.trans (Eq.trans z2 z5) z8) (Eq.trans (Eq.trans (Eq.trans (Eq.trans test15_13 (Eq.symm _h14)) z2) z5) z8)
  by_cases test15_10 : T.y7 = T.y2
  · have z0 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.trans _h11 (Eq.symm test15_10))
    have z1 : T.x7 = T.x2 := moveX G T.e4 T.e11 test15_10
    have z2 : T.y4 = T.y0 := moveY G T.e6 T.e15 (Eq.symm z0)
    have z3 : T.x6 = T.x1 := moveX G T.e7 T.e14 z2
    have z4 : T.y5 = T.y1 := moveY G T.e8 T.e13 z3
    exact node16 G T _h4 (Eq.symm z0) z3 z1 _h11 z2 z4 (Eq.trans _h14 z4) test15_10
  by_cases test7_3 : T.x7 = T.x3
  · have z0 : T.y3 = T.y6 := moveY G T.e1 T.e3 (Eq.trans _h4 (Eq.symm test7_3))
    have z1 : T.x6 = T.x2 := moveX G T.e8 T.e11 (Eq.trans (Eq.trans (Eq.symm _h14) (Eq.symm z0)) _h11)
    have z2 : T.x0 = T.x4 := moveX G T.e0 T.e2 z0
    have z3 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.trans test7_3 (Eq.symm _h4)) (Eq.symm z2))
    have z4 : T.y4 = T.y1 := moveY G T.e7 T.e12 z1
    have z5 : T.x5 = T.x1 := moveX G T.e6 T.e13 z4
    exact node7 G T (Eq.trans (Eq.symm _h4) (Eq.symm z2)) (Eq.symm z2) z5 z1 (Eq.trans (Eq.trans test7_3 (Eq.symm _h4)) (Eq.symm z2)) _h11 z4 (Eq.trans (Eq.trans (Eq.symm _h14) (Eq.symm z0)) _h11) (Eq.trans (Eq.symm z0) _h11) z3
  by_cases test13_10 : T.y5 = T.y2
  · have z0 : T.x0 = T.x4 := moveX G T.e0 T.e2 (Eq.trans (Eq.trans _h11 (Eq.symm test13_10)) (Eq.symm _h14))
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 (Eq.trans (Eq.trans _h11 (Eq.symm test13_10)) (Eq.symm _h14))
    have z2 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm z1) (Eq.symm z0))
    have z3 : T.x6 = T.x2 := moveX G T.e8 T.e11 test13_10
    have z4 : T.y4 = T.y1 := moveY G T.e7 T.e12 z3
    have z5 : T.x5 = T.x1 := moveX G T.e6 T.e13 z4
    exact node7 G T (Eq.trans (Eq.symm _h4) (Eq.symm z0)) (Eq.symm z0) z5 z3 (Eq.trans (Eq.symm z1) (Eq.symm z0)) _h11 z4 test13_10 (Eq.trans _h14 test13_10) z2
  left
  refine ⟨T.x2, [(T.x2, T.y4), (T.x5, T.y7), (T.x7, T.y5), (T.x3, T.y2)], ?_, ?_, ?_, by change 4 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e16 rfl rfl) (transport G T.e6 rfl rfl) (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e5 rfl rfl) (transport G T.e4 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e3 rfl _h14) (transport G T.e2 _h4 _h14) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e1 _h4 _h11) (transport G T.e11 rfl rfl) (Trace.nil _)))))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node18 (_h5 : T.x5 = T.x0) (_h6 : T.x6 = T.x1) (_h12 : T.y4 = T.y0) (_h13 : T.y5 = T.y1) (_h15 : T.y7 = T.y3) : Alternative G T := by
  classical
  by_cases test1_2 : T.x1 = T.x2
  · have z0 : T.y4 = T.y1 := moveY G T.e7 T.e12 (Eq.trans _h6 test1_2)
    have z1 : T.y5 = T.y2 := moveY G T.e8 T.e11 (Eq.trans _h6 test1_2)
    have z2 : T.x6 = T.x0 := moveX G T.e8 T.e15 (Eq.trans (Eq.trans _h13 (Eq.symm z0)) _h12)
    have z3 : T.x3 = T.x2 := moveX G T.e9 T.e16 (Eq.trans _h13 (Eq.symm z0))
    have z4 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.trans (Eq.symm z2) _h6) test1_2) (Eq.symm z3))
    have z5 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans (Eq.trans z4 _h13) (Eq.symm z0))
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans (Eq.trans z5 z2) (Eq.symm _h5))
    have z7 : T.x7 = T.x6 := moveX G T.e3 T.e7 (Eq.trans (Eq.trans (Eq.trans (Eq.trans z6 _h15) z4) _h13) (Eq.symm z0))
    exact node0 G T (Eq.trans (Eq.symm _h6) z2) (Eq.trans (Eq.trans (Eq.symm test1_2) (Eq.symm _h6)) z2) (Eq.trans (Eq.trans (Eq.trans z3 (Eq.symm test1_2)) (Eq.symm _h6)) z2) (Eq.trans z5 z2) _h5 z2 (Eq.trans z7 z2) (Eq.trans (Eq.symm z0) _h12) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z1) _h13) (Eq.symm z0)) _h12) (Eq.trans (Eq.trans (Eq.trans z4 _h13) (Eq.symm z0)) _h12) _h12 (Eq.trans (Eq.trans _h13 (Eq.symm z0)) _h12) (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.trans z6 _h15) z4) _h13) (Eq.symm z0)) _h12) (Eq.trans (Eq.trans (Eq.trans (Eq.trans _h15 z4) _h13) (Eq.symm z0)) _h12)
  by_cases test8_9 : T.y0 = T.y1
  · have z0 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.trans _h12 test8_9) (Eq.symm _h13))
    have z1 : T.x6 = T.x2 := moveX G T.e7 T.e12 (Eq.trans _h12 test8_9)
    have z2 : T.y5 = T.y2 := moveY G T.e8 T.e11 z1
    have z3 : T.x3 = T.x2 := moveX G T.e9 T.e16 (Eq.trans (Eq.trans _h13 (Eq.symm test8_9)) (Eq.symm _h12))
    have z4 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h5) z0) z1) (Eq.symm z3))
    have z5 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans (Eq.trans (Eq.trans z4 _h13) (Eq.symm test8_9)) (Eq.symm _h12))
    have z6 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z5 (Eq.symm z0))
    have z7 : T.x7 = T.x6 := moveX G T.e3 T.e7 (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.trans z6 _h15) z4) _h13) (Eq.symm test8_9)) (Eq.symm _h12))
    exact node0 G T (Eq.trans (Eq.trans (Eq.symm _h6) (Eq.symm z0)) _h5) (Eq.trans (Eq.trans (Eq.symm z1) (Eq.symm z0)) _h5) (Eq.trans (Eq.trans (Eq.trans z3 (Eq.symm z1)) (Eq.symm z0)) _h5) (Eq.trans (Eq.trans z5 (Eq.symm z0)) _h5) _h5 (Eq.trans (Eq.symm z0) _h5) (Eq.trans (Eq.trans z7 (Eq.symm z0)) _h5) (Eq.symm test8_9) (Eq.trans (Eq.trans (Eq.symm z2) _h13) (Eq.symm test8_9)) (Eq.trans (Eq.trans z4 _h13) (Eq.symm test8_9)) _h12 (Eq.trans _h13 (Eq.symm test8_9)) (Eq.trans (Eq.trans (Eq.trans (Eq.trans z6 _h15) z4) _h13) (Eq.symm test8_9)) (Eq.trans (Eq.trans (Eq.trans _h15 z4) _h13) (Eq.symm test8_9))
  left
  refine ⟨T.x1, [(T.x1, T.y0), (T.x2, T.y1)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e7 _h6 _h12) (transport G T.e16 rfl _h12) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e12 rfl rfl) (transport G T.e8 _h6 _h13) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node19 (_h5 : T.x5 = T.x1) (_h6 : T.x6 = T.x2) (_h12 : T.y4 = T.y1) (_h13 : T.y5 = T.y2) : Alternative G T := by
  classical
  left
  refine ⟨T.x2, [(T.x2, T.y1)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e7 _h6 _h12) (transport G T.e16 rfl _h12) (Trace.nil _))
  · simp
  · simp

private theorem node20 (_h5 : T.x5 = T.x2) (_h6 : T.x6 = T.x3) (_h7 : T.x7 = T.x2) (_h12 : T.y4 = T.y2) (_h14 : T.y6 = T.y1) (_h15 : T.y7 = T.y2) : Alternative G T := by
  classical
  left
  refine ⟨T.x2, [(T.x2, T.y2)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e5 _h5 _h15) (transport G T.e4 _h7 _h15) (Trace.nil _))
  · simp
  · simp

private theorem node21 (_h5 : T.x5 = T.x4) (_h6 : T.x6 = T.x0) (_h13 : T.y5 = T.y0) (_h15 : T.y7 = T.y6) : Alternative G T := by
  classical
  left
  refine ⟨T.x7, [(T.x7, T.y6)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e3 rfl rfl) (transport G T.e4 rfl _h15) (Trace.nil _))
  · simp
  · simp

private theorem node22 (_h5 : T.x5 = T.x4) (_h15 : T.y7 = T.y6) : Alternative G T := by
  classical
  left
  refine ⟨T.x7, [(T.x7, T.y6)], ?_, ?_, ?_, by change 1 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e3 rfl rfl) (transport G T.e4 rfl _h15) (Trace.nil _))
  · simp
  · simp

private theorem node23 (_h6 : T.x6 = T.x0) (_h13 : T.y5 = T.y0) : Alternative G T := by
  classical
  by_cases test0_5 : T.x0 = T.x5
  · have z0 : T.y3 = T.y7 := moveY G T.e0 T.e5 test0_5
    have z1 : T.y4 = T.y5 := moveY G T.e6 T.e8 (Eq.trans (Eq.symm test0_5) (Eq.symm _h6))
    have z2 : T.x6 = T.x1 := moveX G T.e7 T.e14 (Eq.trans z1 _h13)
    have z3 : T.y5 = T.y1 := moveY G T.e8 T.e13 z2
    have z4 : T.x3 = T.x2 := moveX G T.e9 T.e16 (Eq.symm z1)
    have z5 : T.y2 = T.y1 := moveY G T.e10 T.e12 z4
    have z6 : T.x3 = T.x1 := moveX G T.e10 T.e14 (Eq.trans (Eq.trans z5 (Eq.symm z3)) _h13)
    have z7 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm _h6) z2) (Eq.symm z6))
    have z8 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans z7 (Eq.symm z1))
    have z9 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans (Eq.trans z8 _h6) test0_5)
    have z10 : T.x7 = T.x6 := moveX G T.e3 T.e7 (Eq.trans (Eq.trans (Eq.trans z9 (Eq.symm z0)) z7) (Eq.symm z1))
    exact node0 G T (Eq.trans (Eq.symm z2) _h6) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z4) z6) (Eq.symm z2)) _h6) (Eq.trans (Eq.trans z6 (Eq.symm z2)) _h6) (Eq.trans z8 _h6) (Eq.symm test0_5) _h6 (Eq.trans z10 _h6) (Eq.trans (Eq.symm z3) _h13) (Eq.trans (Eq.trans z5 (Eq.symm z3)) _h13) (Eq.trans z7 _h13) (Eq.trans z1 _h13) _h13 (Eq.trans (Eq.trans (Eq.trans z9 (Eq.symm z0)) z7) _h13) (Eq.trans (Eq.trans (Eq.symm z0) z7) _h13)
  by_cases test0_7 : T.x0 = T.x7
  · have z0 : T.y6 = T.y4 := moveY G T.e3 T.e7 (Eq.trans (Eq.symm test0_7) (Eq.symm _h6))
    have z1 : T.y7 = T.y5 := moveY G T.e4 T.e8 (Eq.trans (Eq.symm test0_7) (Eq.symm _h6))
    have z2 : T.x5 = T.x3 := moveX G T.e5 T.e9 z1
    have z3 : T.x4 = T.x2 := moveX G T.e2 T.e16 z0
    have z4 : T.y3 = T.y1 := moveY G T.e1 T.e12 z3
    exact node14 G T z3 z2 _h6 (Eq.symm test0_7) z4 _h13 z0 (Eq.trans z1 _h13)
  by_cases test0_4 : T.x0 = T.x4
  · have z0 : T.y3 = T.y6 := moveY G T.e0 T.e2 test0_4
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 z0
    have z2 : T.y3 = T.y4 := moveY G T.e1 T.e7 (Eq.trans (Eq.symm test0_4) (Eq.symm _h6))
    have z3 : T.x4 = T.x2 := moveX G T.e2 T.e16 (Eq.trans (Eq.symm z0) z2)
    have z4 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans (Eq.symm z1) z3)
    have z5 : T.y7 = T.y5 := moveY G T.e4 T.e8 (Eq.trans (Eq.trans (Eq.symm z1) (Eq.symm test0_4)) (Eq.symm _h6))
    have z6 : T.y7 = T.y2 := moveY G T.e4 T.e11 (Eq.trans (Eq.symm z1) z3)
    have z7 : T.x5 = T.x3 := moveX G T.e5 T.e9 z5
    have z8 : T.x5 = T.x1 := moveX G T.e6 T.e13 (Eq.trans (Eq.trans (Eq.symm z2) z0) z4)
    exact node3 G T (Eq.trans (Eq.symm z3) (Eq.symm test0_4)) (Eq.trans (Eq.symm z7) z8) (Eq.symm test0_4) z8 _h6 (Eq.trans (Eq.symm z1) (Eq.symm test0_4)) (Eq.trans (Eq.trans (Eq.symm z6) z5) _h13) (Eq.trans z0 z4) (Eq.trans (Eq.trans (Eq.symm z2) z0) z4) _h13 z4 (Eq.trans z5 _h13)
  by_cases test12_15 : T.y4 = T.y7
  · have z0 : T.x7 = T.x5 := moveX G T.e4 T.e6 (Eq.symm test12_15)
    have z1 : T.x5 = T.x2 := moveX G T.e5 T.e16 (Eq.symm test12_15)
    have z2 : T.y4 = T.y2 := moveY G T.e6 T.e11 z1
    have z3 : T.x6 = T.x3 := moveX G T.e7 T.e10 z2
    have z4 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.symm _h6) z3)
    have z5 : T.x4 = T.x1 := moveX G T.e1 T.e14 (Eq.trans z4 _h13)
    have z6 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans z0 z1)
    exact node8 G T (Eq.trans (Eq.symm z3) _h6) z5 z1 _h6 (Eq.trans z0 z1) (Eq.trans z4 _h13) z2 _h13 z6 (Eq.trans (Eq.symm test12_15) z2)
  by_cases test12_14 : T.y4 = T.y6
  · have z0 : T.x4 = T.x2 := moveX G T.e2 T.e16 (Eq.symm test12_14)
    have z1 : T.x7 = T.x6 := moveX G T.e3 T.e7 (Eq.symm test12_14)
    have z2 : T.y7 = T.y5 := moveY G T.e4 T.e8 z1
    have z3 : T.x5 = T.x3 := moveX G T.e5 T.e9 z2
    have z4 : T.y3 = T.y1 := moveY G T.e1 T.e12 z0
    exact node14 G T z0 z3 _h6 (Eq.trans z1 _h6) z4 _h13 (Eq.symm test12_14) (Eq.trans z2 _h13)
  by_cases test12_11 : T.y4 = T.y3
  · have z0 : T.x0 = T.x2 := moveX G T.e0 T.e16 (Eq.symm test12_11)
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.symm test12_11)
    have z2 : T.y3 = T.y1 := moveY G T.e1 T.e12 (Eq.trans (Eq.trans z1 _h6) z0)
    have z3 : T.y6 = T.y4 := moveY G T.e2 T.e16 (Eq.trans (Eq.trans z1 _h6) z0)
    have z4 : T.x7 = T.x6 := moveX G T.e3 T.e7 z3
    have z5 : T.y7 = T.y5 := moveY G T.e4 T.e8 z4
    have z6 : T.y7 = T.y2 := moveY G T.e4 T.e11 (Eq.trans (Eq.trans z4 _h6) z0)
    have z7 : T.x5 = T.x3 := moveX G T.e5 T.e9 z5
    have z8 : T.x5 = T.x1 := moveX G T.e6 T.e13 (Eq.trans test12_11 z2)
    exact node3 G T (Eq.symm z0) (Eq.trans (Eq.symm z7) z8) (Eq.trans z1 _h6) z8 _h6 (Eq.trans z4 _h6) (Eq.trans (Eq.trans (Eq.symm z6) z5) _h13) z2 (Eq.trans test12_11 z2) _h13 (Eq.trans (Eq.trans z3 test12_11) z2) (Eq.trans z5 _h13)
  by_cases test5_7 : T.x5 = T.x7
  · have z0 : T.y7 = T.y4 := moveY G T.e4 T.e6 (Eq.symm test5_7)
    have z1 : T.x5 = T.x2 := moveX G T.e5 T.e16 z0
    have z2 : T.y4 = T.y2 := moveY G T.e6 T.e11 z1
    have z3 : T.x6 = T.x3 := moveX G T.e7 T.e10 z2
    have z4 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.symm _h6) z3)
    have z5 : T.x4 = T.x1 := moveX G T.e1 T.e14 (Eq.trans z4 _h13)
    have z6 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans (Eq.symm test5_7) z1)
    exact node8 G T (Eq.trans (Eq.symm z3) _h6) z5 z1 _h6 (Eq.trans (Eq.symm test5_7) z1) (Eq.trans z4 _h13) z2 _h13 z6 (Eq.trans z0 z2)
  by_cases test5_4 : T.x5 = T.x4
  · have z0 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.symm test5_4)
    exact node21 G T test5_4 _h6 _h13 (Eq.symm z0)
  by_cases test15_14 : T.y7 = T.y6
  · have z0 : T.x4 = T.x5 := moveX G T.e2 T.e5 (Eq.symm test15_14)
    exact node21 G T (Eq.symm z0) _h6 _h13 test15_14
  by_cases test15_11 : T.y7 = T.y3
  · have z0 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.symm test15_11)
    have z1 : T.y4 = T.y5 := moveY G T.e6 T.e8 (Eq.trans (Eq.symm z0) (Eq.symm _h6))
    have z2 : T.x6 = T.x1 := moveX G T.e7 T.e14 (Eq.trans z1 _h13)
    have z3 : T.y5 = T.y1 := moveY G T.e8 T.e13 z2
    have z4 : T.x3 = T.x2 := moveX G T.e9 T.e16 (Eq.symm z1)
    have z5 : T.y2 = T.y1 := moveY G T.e10 T.e12 z4
    have z6 : T.x3 = T.x1 := moveX G T.e10 T.e14 (Eq.trans (Eq.trans z5 (Eq.symm z3)) _h13)
    have z7 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm _h6) z2) (Eq.symm z6))
    have z8 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans z7 (Eq.symm z1))
    have z9 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans (Eq.trans z8 _h6) z0)
    have z10 : T.x7 = T.x6 := moveX G T.e3 T.e7 (Eq.trans (Eq.trans (Eq.trans z9 test15_11) z7) (Eq.symm z1))
    exact node0 G T (Eq.trans (Eq.symm z2) _h6) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z4) z6) (Eq.symm z2)) _h6) (Eq.trans (Eq.trans z6 (Eq.symm z2)) _h6) (Eq.trans z8 _h6) (Eq.symm z0) _h6 (Eq.trans z10 _h6) (Eq.trans (Eq.symm z3) _h13) (Eq.trans (Eq.trans z5 (Eq.symm z3)) _h13) (Eq.trans z7 _h13) (Eq.trans z1 _h13) _h13 (Eq.trans (Eq.trans (Eq.trans z9 test15_11) z7) _h13) (Eq.trans (Eq.trans test15_11 z7) _h13)
  by_cases test7_4 : T.x7 = T.x4
  · have z0 : T.y3 = T.y6 := moveY G T.e1 T.e3 (Eq.symm test7_4)
    have z1 : T.x0 = T.x4 := moveX G T.e0 T.e2 z0
    have z2 : T.y3 = T.y4 := moveY G T.e1 T.e7 (Eq.trans (Eq.symm z1) (Eq.symm _h6))
    have z3 : T.x4 = T.x2 := moveX G T.e2 T.e16 (Eq.trans (Eq.symm z0) z2)
    have z4 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans test7_4 z3)
    have z5 : T.y7 = T.y5 := moveY G T.e4 T.e8 (Eq.trans (Eq.trans test7_4 (Eq.symm z1)) (Eq.symm _h6))
    have z6 : T.y7 = T.y2 := moveY G T.e4 T.e11 (Eq.trans test7_4 z3)
    have z7 : T.x5 = T.x3 := moveX G T.e5 T.e9 z5
    have z8 : T.x5 = T.x1 := moveX G T.e6 T.e13 (Eq.trans (Eq.trans (Eq.symm z2) z0) z4)
    exact node3 G T (Eq.trans (Eq.symm z3) (Eq.symm z1)) (Eq.trans (Eq.symm z7) z8) (Eq.symm z1) z8 _h6 (Eq.trans test7_4 (Eq.symm z1)) (Eq.trans (Eq.trans (Eq.symm z6) z5) _h13) (Eq.trans z0 z4) (Eq.trans (Eq.trans (Eq.symm z2) z0) z4) _h13 z4 (Eq.trans z5 _h13)
  by_cases test14_11 : T.y6 = T.y3
  · have z0 : T.x0 = T.x4 := moveX G T.e0 T.e2 (Eq.symm test14_11)
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 (Eq.symm test14_11)
    have z2 : T.y3 = T.y4 := moveY G T.e1 T.e7 (Eq.trans (Eq.symm z0) (Eq.symm _h6))
    have z3 : T.x4 = T.x2 := moveX G T.e2 T.e16 (Eq.trans test14_11 z2)
    have z4 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans (Eq.symm z1) z3)
    have z5 : T.y7 = T.y5 := moveY G T.e4 T.e8 (Eq.trans (Eq.trans (Eq.symm z1) (Eq.symm z0)) (Eq.symm _h6))
    have z6 : T.y7 = T.y2 := moveY G T.e4 T.e11 (Eq.trans (Eq.symm z1) z3)
    have z7 : T.x5 = T.x3 := moveX G T.e5 T.e9 z5
    have z8 : T.x5 = T.x1 := moveX G T.e6 T.e13 (Eq.trans (Eq.trans (Eq.symm z2) (Eq.symm test14_11)) z4)
    exact node3 G T (Eq.trans (Eq.symm z3) (Eq.symm z0)) (Eq.trans (Eq.symm z7) z8) (Eq.symm z0) z8 _h6 (Eq.trans (Eq.symm z1) (Eq.symm z0)) (Eq.trans (Eq.trans (Eq.symm z6) z5) _h13) (Eq.trans (Eq.symm test14_11) z4) (Eq.trans (Eq.trans (Eq.symm z2) (Eq.symm test14_11)) z4) _h13 z4 (Eq.trans z5 _h13)
  left
  refine ⟨T.x0, [(T.x0, T.y4), (T.x5, T.y7), (T.x7, T.y6), (T.x4, T.y3)], ?_, ?_, ?_, by change 4 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e7 _h6 rfl) (transport G T.e6 rfl rfl) (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e5 rfl rfl) (transport G T.e4 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e3 rfl rfl) (transport G T.e2 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e1 rfl rfl) (transport G T.e0 rfl rfl) (Trace.nil _)))))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node24 (_h7 : T.x7 = T.x0) (_h15 : T.y7 = T.y0) : Alternative G T := by
  classical
  by_cases test0_4 : T.x0 = T.x4
  · have z0 : T.y3 = T.y6 := moveY G T.e0 T.e2 test0_4
    exact node11 G T (Eq.symm test0_4) _h7 (Eq.symm z0) _h15
  by_cases test14_11 : T.y6 = T.y3
  · have z0 : T.x0 = T.x4 := moveX G T.e0 T.e2 (Eq.symm test14_11)
    exact node11 G T (Eq.symm z0) _h7 test14_11 _h15
  left
  refine ⟨T.x0, [(T.x0, T.y6), (T.x4, T.y3)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e3 _h7 rfl) (transport G T.e2 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 1) (transport G T.e1 rfl rfl) (transport G T.e0 rfl rfl) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node25 (_h7 : T.x7 = T.x1) (_h14 : T.y6 = T.y0) (_h15 : T.y7 = T.y1) : Alternative G T := by
  classical
  by_cases test0_4 : T.x0 = T.x4
  · have z0 : T.y3 = T.y6 := moveY G T.e0 T.e2 test0_4
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 z0
    have z2 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm z1) (Eq.symm test0_4))
    have z3 : T.x2 = T.x1 := moveX G T.e12 T.e14 (Eq.trans (Eq.symm _h15) z2)
    have z4 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.trans (Eq.trans z0 _h14) (Eq.symm z2))
    have z5 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.trans (Eq.trans test0_4 z1) _h7) (Eq.symm z3))
    have z6 : T.x4 = T.x6 := moveX G T.e1 T.e7 z5
    have z7 : T.y7 = T.y5 := moveY G T.e4 T.e8 (Eq.trans (Eq.symm z1) z6)
    have z8 : T.y7 = T.y2 := moveY G T.e4 T.e11 (Eq.trans _h7 (Eq.symm z3))
    have z9 : T.x5 = T.x3 := moveX G T.e5 T.e9 z7
    exact node0 G T (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z1)) (Eq.symm test0_4)) (Eq.trans (Eq.trans (Eq.trans z3 (Eq.symm _h7)) (Eq.symm z1)) (Eq.symm test0_4)) (Eq.trans (Eq.symm z9) (Eq.symm z4)) (Eq.symm test0_4) (Eq.symm z4) (Eq.trans (Eq.symm z6) (Eq.symm test0_4)) (Eq.trans (Eq.symm z1) (Eq.symm test0_4)) (Eq.trans (Eq.symm _h15) z2) (Eq.trans (Eq.symm z8) z2) (Eq.trans z0 _h14) (Eq.trans (Eq.trans (Eq.symm z5) z0) _h14) (Eq.trans (Eq.symm z7) z2) _h14 z2
  by_cases test11_8 : T.y3 = T.y0
  · have z0 : T.x0 = T.x4 := moveX G T.e0 T.e2 (Eq.trans test11_8 (Eq.symm _h14))
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 (Eq.trans test11_8 (Eq.symm _h14))
    have z2 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm z1) (Eq.symm z0))
    have z3 : T.x2 = T.x1 := moveX G T.e12 T.e14 (Eq.trans (Eq.symm _h15) z2)
    have z4 : T.x0 = T.x5 := moveX G T.e0 T.e5 (Eq.trans test11_8 (Eq.symm z2))
    have z5 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.trans (Eq.trans z0 z1) _h7) (Eq.symm z3))
    have z6 : T.x4 = T.x6 := moveX G T.e1 T.e7 z5
    have z7 : T.y7 = T.y5 := moveY G T.e4 T.e8 (Eq.trans (Eq.symm z1) z6)
    have z8 : T.y7 = T.y2 := moveY G T.e4 T.e11 (Eq.trans _h7 (Eq.symm z3))
    have z9 : T.x5 = T.x3 := moveX G T.e5 T.e9 z7
    exact node0 G T (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z1)) (Eq.symm z0)) (Eq.trans (Eq.trans (Eq.trans z3 (Eq.symm _h7)) (Eq.symm z1)) (Eq.symm z0)) (Eq.trans (Eq.symm z9) (Eq.symm z4)) (Eq.symm z0) (Eq.symm z4) (Eq.trans (Eq.symm z6) (Eq.symm z0)) (Eq.trans (Eq.symm z1) (Eq.symm z0)) (Eq.trans (Eq.symm _h15) z2) (Eq.trans (Eq.symm z8) z2) test11_8 (Eq.trans (Eq.symm z5) test11_8) (Eq.trans (Eq.symm z7) z2) _h14 z2
  left
  refine ⟨T.x0, [(T.x0, T.y3), (T.x4, T.y0)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 0) (transport G T.e0 rfl rfl) (transport G T.e1 rfl rfl) (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e2 rfl _h14) (transport G T.e15 rfl rfl) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node26 (_h7 : T.x7 = T.x2) (_h14 : T.y6 = T.y1) (_h15 : T.y7 = T.y2) : Alternative G T := by
  classical
  by_cases test2_5 : T.x2 = T.x5
  · have z0 : T.y7 = T.y4 := moveY G T.e4 T.e6 (Eq.trans _h7 test2_5)
    have z1 : T.x6 = T.x3 := moveX G T.e7 T.e10 (Eq.trans (Eq.symm z0) _h15)
    exact node20 G T (Eq.symm test2_5) z1 _h7 (Eq.trans (Eq.symm z0) _h15) _h14 _h15
  by_cases test12_10 : T.y4 = T.y2
  · have z0 : T.x7 = T.x5 := moveX G T.e4 T.e6 (Eq.trans _h15 (Eq.symm test12_10))
    have z1 : T.x6 = T.x3 := moveX G T.e7 T.e10 test12_10
    exact node20 G T (Eq.trans (Eq.symm z0) _h7) z1 _h7 test12_10 _h14 _h15
  left
  refine ⟨T.x2, [(T.x2, T.y4), (T.x5, T.y2)], ?_, ?_, ?_, by change 2 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e16 rfl rfl) (transport G T.e6 rfl rfl) (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e5 rfl _h15) (transport G T.e4 _h7 _h15) (Trace.nil _)))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node27 (_h7 : T.x7 = T.x3) (_h14 : T.y6 = T.y2) : Alternative G T := by
  classical
  by_cases test0_4 : T.x0 = T.x4
  · have z0 : T.y3 = T.y6 := moveY G T.e0 T.e2 test0_4
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 z0
    have z2 : T.y6 = T.y5 := moveY G T.e2 T.e9 (Eq.trans z1 _h7)
    have z3 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm z1) (Eq.symm test0_4))
    have z4 : T.x6 = T.x2 := moveX G T.e8 T.e11 (Eq.trans (Eq.symm z2) _h14)
    have z5 : T.y4 = T.y1 := moveY G T.e7 T.e12 z4
    have z6 : T.x5 = T.x1 := moveX G T.e6 T.e13 z5
    exact node7 G T (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z1)) (Eq.symm test0_4)) (Eq.symm test0_4) z6 z4 (Eq.trans (Eq.symm z1) (Eq.symm test0_4)) (Eq.trans z0 _h14) z5 (Eq.trans (Eq.symm z2) _h14) _h14 z3
  by_cases test0_2 : T.x0 = T.x2
  · have z0 : T.y3 = T.y4 := moveY G T.e0 T.e16 test0_2
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 z0
    have z2 : T.y2 = T.y0 := moveY G T.e11 T.e15 (Eq.symm test0_2)
    have z3 : T.x7 = T.x1 := moveX G T.e3 T.e14 (Eq.trans _h14 z2)
    have z4 : T.y7 = T.y1 := moveY G T.e4 T.e13 z3
    exact node5 G T (Eq.symm test0_2) (Eq.trans (Eq.symm _h7) z3) (Eq.symm z1) z3 z2 (Eq.symm z0) (Eq.trans _h14 z2) z4
  by_cases test0_1 : T.x0 = T.x1
  · have z0 : T.y1 = T.y0 := moveY G T.e13 T.e15 (Eq.symm test0_1)
    have z1 : T.x2 = T.x1 := moveX G T.e12 T.e14 z0
    have z2 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans test0_1 (Eq.symm z1))
    have z3 : T.x4 = T.x6 := moveX G T.e1 T.e7 z2
    have z4 : T.y2 = T.y1 := moveY G T.e11 T.e13 z1
    have z5 : T.x7 = T.x2 := moveX G T.e3 T.e12 (Eq.trans _h14 z4)
    have z6 : T.y7 = T.y2 := moveY G T.e4 T.e11 z5
    have z7 : T.y5 = T.y4 := moveY G T.e9 T.e16 (Eq.trans (Eq.symm _h7) z5)
    have z8 : T.x4 = T.x5 := moveX G T.e2 T.e5 (Eq.trans _h14 (Eq.symm z6))
    exact node1 G T (Eq.symm test0_1) (Eq.trans z1 (Eq.symm test0_1)) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h7) z5) z1) (Eq.symm test0_1)) (Eq.symm z8) (Eq.symm z3) (Eq.trans (Eq.trans z5 z1) (Eq.symm test0_1)) z0 (Eq.trans z4 z0) (Eq.symm z2) (Eq.trans z7 (Eq.symm z2)) (Eq.trans (Eq.trans _h14 z4) z0) (Eq.trans (Eq.trans z6 z4) z0)
  by_cases test11_10 : T.y3 = T.y2
  · have z0 : T.x0 = T.x4 := moveX G T.e0 T.e2 (Eq.trans test11_10 (Eq.symm _h14))
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 (Eq.trans test11_10 (Eq.symm _h14))
    have z2 : T.y6 = T.y5 := moveY G T.e2 T.e9 (Eq.trans z1 _h7)
    have z3 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm z1) (Eq.symm z0))
    have z4 : T.x6 = T.x2 := moveX G T.e8 T.e11 (Eq.trans (Eq.symm z2) _h14)
    have z5 : T.y4 = T.y1 := moveY G T.e7 T.e12 z4
    have z6 : T.x5 = T.x1 := moveX G T.e6 T.e13 z5
    exact node7 G T (Eq.trans (Eq.trans (Eq.symm _h7) (Eq.symm z1)) (Eq.symm z0)) (Eq.symm z0) z6 z4 (Eq.trans (Eq.symm z1) (Eq.symm z0)) test11_10 z5 (Eq.trans (Eq.symm z2) _h14) _h14 z3
  by_cases test11_9 : T.y3 = T.y1
  · have z0 : T.x4 = T.x2 := moveX G T.e1 T.e12 test11_9
    have z1 : T.y6 = T.y4 := moveY G T.e2 T.e16 z0
    have z2 : T.x7 = T.x6 := moveX G T.e3 T.e7 z1
    have z3 : T.y7 = T.y5 := moveY G T.e4 T.e8 z2
    have z4 : T.x5 = T.x3 := moveX G T.e5 T.e9 z3
    have z5 : T.y4 = T.y5 := moveY G T.e6 T.e8 (Eq.trans (Eq.trans z4 (Eq.symm _h7)) z2)
    have z6 : T.x5 = T.x2 := moveX G T.e6 T.e11 (Eq.trans (Eq.symm z1) _h14)
    have z7 : T.y4 = T.y1 := moveY G T.e7 T.e12 (Eq.trans (Eq.trans (Eq.trans (Eq.symm z2) _h7) (Eq.symm z4)) z6)
    have z8 : T.x6 = T.x1 := moveX G T.e8 T.e13 (Eq.trans (Eq.symm z5) z7)
    have z9 : T.y2 = T.y0 := moveY G T.e10 T.e14 (Eq.trans (Eq.trans (Eq.symm _h7) z2) z8)
    have z10 : T.x2 = T.x0 := moveX G T.e11 T.e15 z9
    exact node0 G T (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm z8) (Eq.symm z2)) _h7) (Eq.symm z4)) z6) z10) z10 (Eq.trans (Eq.trans (Eq.symm z4) z6) z10) (Eq.trans z0 z10) (Eq.trans z6 z10) (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm z2) _h7) (Eq.symm z4)) z6) z10) (Eq.trans (Eq.trans (Eq.trans _h7 (Eq.symm z4)) z6) z10) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z7) (Eq.symm z1)) _h14) z9) z9 (Eq.trans (Eq.trans (Eq.trans (Eq.trans test11_9 (Eq.symm z7)) (Eq.symm z1)) _h14) z9) (Eq.trans (Eq.trans (Eq.symm z1) _h14) z9) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z5) (Eq.symm z1)) _h14) z9) (Eq.trans _h14 z9) (Eq.trans (Eq.trans (Eq.trans (Eq.trans z3 (Eq.symm z5)) (Eq.symm z1)) _h14) z9)
  by_cases test11_8 : T.y3 = T.y0
  · have z0 : T.x4 = T.x1 := moveX G T.e1 T.e14 test11_8
    exact node12 G T z0 _h7 test11_8 _h14
  by_cases test4_2 : T.x4 = T.x2
  · have z0 : T.y3 = T.y1 := moveY G T.e1 T.e12 test4_2
    have z1 : T.y6 = T.y4 := moveY G T.e2 T.e16 test4_2
    have z2 : T.x7 = T.x6 := moveX G T.e3 T.e7 z1
    have z3 : T.y7 = T.y5 := moveY G T.e4 T.e8 z2
    have z4 : T.x5 = T.x3 := moveX G T.e5 T.e9 z3
    have z5 : T.y4 = T.y5 := moveY G T.e6 T.e8 (Eq.trans (Eq.trans z4 (Eq.symm _h7)) z2)
    have z6 : T.x5 = T.x2 := moveX G T.e6 T.e11 (Eq.trans (Eq.symm z1) _h14)
    have z7 : T.y4 = T.y1 := moveY G T.e7 T.e12 (Eq.trans (Eq.trans (Eq.trans (Eq.symm z2) _h7) (Eq.symm z4)) z6)
    have z8 : T.x6 = T.x1 := moveX G T.e8 T.e13 (Eq.trans (Eq.symm z5) z7)
    have z9 : T.y2 = T.y0 := moveY G T.e10 T.e14 (Eq.trans (Eq.trans (Eq.symm _h7) z2) z8)
    have z10 : T.x2 = T.x0 := moveX G T.e11 T.e15 z9
    exact node0 G T (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm z8) (Eq.symm z2)) _h7) (Eq.symm z4)) z6) z10) z10 (Eq.trans (Eq.trans (Eq.symm z4) z6) z10) (Eq.trans test4_2 z10) (Eq.trans z6 z10) (Eq.trans (Eq.trans (Eq.trans (Eq.trans (Eq.symm z2) _h7) (Eq.symm z4)) z6) z10) (Eq.trans (Eq.trans (Eq.trans _h7 (Eq.symm z4)) z6) z10) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z7) (Eq.symm z1)) _h14) z9) z9 (Eq.trans (Eq.trans (Eq.trans (Eq.trans z0 (Eq.symm z7)) (Eq.symm z1)) _h14) z9) (Eq.trans (Eq.trans (Eq.symm z1) _h14) z9) (Eq.trans (Eq.trans (Eq.trans (Eq.symm z5) (Eq.symm z1)) _h14) z9) (Eq.trans _h14 z9) (Eq.trans (Eq.trans (Eq.trans (Eq.trans z3 (Eq.symm z5)) (Eq.symm z1)) _h14) z9)
  by_cases test4_1 : T.x4 = T.x1
  · have z0 : T.y3 = T.y0 := moveY G T.e1 T.e14 test4_1
    exact node12 G T test4_1 _h7 z0 _h14
  by_cases test10_9 : T.y2 = T.y1
  · have z0 : T.x7 = T.x2 := moveX G T.e3 T.e12 (Eq.trans _h14 test10_9)
    have z1 : T.y7 = T.y2 := moveY G T.e4 T.e11 z0
    have z2 : T.x7 = T.x1 := moveX G T.e4 T.e13 (Eq.trans z1 test10_9)
    have z3 : T.y5 = T.y4 := moveY G T.e9 T.e16 (Eq.trans (Eq.symm _h7) z0)
    have z4 : T.y2 = T.y0 := moveY G T.e10 T.e14 (Eq.trans (Eq.symm _h7) z2)
    have z5 : T.x2 = T.x0 := moveX G T.e11 T.e15 z4
    have z6 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm z5) (Eq.symm z0)) _h7)
    have z7 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans z6 z3)
    have z8 : T.x4 = T.x5 := moveX G T.e2 T.e5 (Eq.trans _h14 (Eq.symm z1))
    exact node1 G T (Eq.trans (Eq.trans (Eq.symm z2) z0) z5) z5 (Eq.trans (Eq.trans (Eq.symm _h7) z0) z5) (Eq.symm z8) (Eq.symm z7) (Eq.trans z0 z5) (Eq.trans (Eq.symm test10_9) z4) z4 (Eq.trans (Eq.symm z3) (Eq.symm z6)) (Eq.symm z6) (Eq.trans _h14 z4) (Eq.trans z1 z4)
  by_cases test10_8 : T.y2 = T.y0
  · have z0 : T.x7 = T.x1 := moveX G T.e3 T.e14 (Eq.trans _h14 test10_8)
    have z1 : T.y7 = T.y1 := moveY G T.e4 T.e13 z0
    have z2 : T.x2 = T.x0 := moveX G T.e11 T.e15 test10_8
    have z3 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.symm z2)
    have z4 : T.x4 = T.x6 := moveX G T.e1 T.e7 z3
    exact node5 G T z2 (Eq.trans (Eq.symm _h7) z0) (Eq.symm z4) z0 test10_8 (Eq.symm z3) (Eq.trans _h14 test10_8) z1
  by_cases test2_1 : T.x2 = T.x1
  · have z0 : T.y2 = T.y1 := moveY G T.e11 T.e13 test2_1
    have z1 : T.y1 = T.y0 := moveY G T.e12 T.e14 test2_1
    have z2 : T.x1 = T.x0 := moveX G T.e13 T.e15 z1
    have z3 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.symm z2) (Eq.symm test2_1))
    have z4 : T.x4 = T.x6 := moveX G T.e1 T.e7 z3
    have z5 : T.x7 = T.x2 := moveX G T.e3 T.e12 (Eq.trans _h14 z0)
    have z6 : T.y7 = T.y2 := moveY G T.e4 T.e11 z5
    have z7 : T.y5 = T.y4 := moveY G T.e9 T.e16 (Eq.trans (Eq.symm _h7) z5)
    have z8 : T.x4 = T.x5 := moveX G T.e2 T.e5 (Eq.trans _h14 (Eq.symm z6))
    exact node1 G T z2 (Eq.trans test2_1 z2) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h7) z5) test2_1) z2) (Eq.symm z8) (Eq.symm z4) (Eq.trans (Eq.trans z5 test2_1) z2) z1 (Eq.trans z0 z1) (Eq.symm z3) (Eq.trans z7 (Eq.symm z3)) (Eq.trans (Eq.trans _h14 z0) z1) (Eq.trans (Eq.trans z6 z0) z1)
  by_cases test9_8 : T.y1 = T.y0
  · have z0 : T.x2 = T.x1 := moveX G T.e12 T.e14 test9_8
    have z1 : T.x1 = T.x0 := moveX G T.e13 T.e15 test9_8
    have z2 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.symm z1) (Eq.symm z0))
    have z3 : T.x4 = T.x6 := moveX G T.e1 T.e7 z2
    have z4 : T.y2 = T.y1 := moveY G T.e11 T.e13 z0
    have z5 : T.x7 = T.x2 := moveX G T.e3 T.e12 (Eq.trans _h14 z4)
    have z6 : T.y7 = T.y2 := moveY G T.e4 T.e11 z5
    have z7 : T.y5 = T.y4 := moveY G T.e9 T.e16 (Eq.trans (Eq.symm _h7) z5)
    have z8 : T.x4 = T.x5 := moveX G T.e2 T.e5 (Eq.trans _h14 (Eq.symm z6))
    exact node1 G T z1 (Eq.trans z0 z1) (Eq.trans (Eq.trans (Eq.trans (Eq.symm _h7) z5) z0) z1) (Eq.symm z8) (Eq.symm z3) (Eq.trans (Eq.trans z5 z0) z1) test9_8 (Eq.trans z4 test9_8) (Eq.symm z2) (Eq.trans z7 (Eq.symm z2)) (Eq.trans (Eq.trans _h14 z4) test9_8) (Eq.trans (Eq.trans z6 z4) test9_8)
  left
  refine ⟨T.x0, [(T.x0, T.y3), (T.x4, T.y2), (T.x2, T.y1), (T.x1, T.y0)], ?_, ?_, ?_, by change 4 ∈ ([1,2,4] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 0) (transport G T.e0 rfl rfl) (transport G T.e1 rfl rfl) (Trace.step (by decide : (1 : Fin 3) ≠ 2) (transport G T.e2 rfl _h14) (transport G T.e11 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e12 rfl rfl) (transport G T.e13 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e14 rfl rfl) (transport G T.e15 rfl rfl) (Trace.nil _)))))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

private theorem node28  : Alternative G T := by
  classical
  by_cases test0_4 : T.x0 = T.x4
  · have z0 : T.y3 = T.y6 := moveY G T.e0 T.e2 test0_4
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 z0
    have z2 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm z1) (Eq.symm test0_4))
    exact node11 G T (Eq.symm test0_4) (Eq.trans (Eq.symm z1) (Eq.symm test0_4)) (Eq.symm z0) z2
  by_cases test0_7 : T.x0 = T.x7
  · have z0 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.symm test0_7)
    exact node24 G T (Eq.symm test0_7) z0
  by_cases test0_5 : T.x0 = T.x5
  · have z0 : T.y3 = T.y7 := moveY G T.e0 T.e5 test0_5
    have z1 : T.y4 = T.y0 := moveY G T.e6 T.e15 (Eq.symm test0_5)
    have z2 : T.x6 = T.x1 := moveX G T.e7 T.e14 z1
    have z3 : T.y5 = T.y1 := moveY G T.e8 T.e13 z2
    exact node18 G T (Eq.symm test0_5) z2 z1 z3 (Eq.symm z0)
  by_cases test0_6 : T.x0 = T.x6
  · have z0 : T.y5 = T.y0 := moveY G T.e8 T.e15 (Eq.symm test0_6)
    exact node23 G T (Eq.symm test0_6) z0
  by_cases test0_3 : T.x0 = T.x3
  · have z0 : T.y3 = T.y5 := moveY G T.e0 T.e9 test0_3
    exact node10 G T (Eq.symm test0_3) (Eq.symm z0)
  by_cases test0_2 : T.x0 = T.x2
  · have z0 : T.y3 = T.y4 := moveY G T.e0 T.e16 test0_2
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 z0
    have z2 : T.y2 = T.y0 := moveY G T.e11 T.e15 (Eq.symm test0_2)
    have z3 : T.x3 = T.x1 := moveX G T.e10 T.e14 z2
    exact node6 G T (Eq.symm test0_2) z3 (Eq.symm z1) z2 (Eq.symm z0)
  by_cases test0_1 : T.x0 = T.x1
  · have z0 : T.y1 = T.y0 := moveY G T.e13 T.e15 (Eq.symm test0_1)
    have z1 : T.x2 = T.x1 := moveX G T.e12 T.e14 z0
    have z2 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans test0_1 (Eq.symm z1))
    have z3 : T.x4 = T.x6 := moveX G T.e1 T.e7 z2
    have z4 : T.y2 = T.y1 := moveY G T.e11 T.e13 z1
    have z5 : T.x3 = T.x2 := moveX G T.e10 T.e12 z4
    have z6 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans test0_1 (Eq.symm z1)) (Eq.symm z5))
    have z7 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z2) z6)
    have z8 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z3 (Eq.symm z7))
    exact node2 G T (Eq.symm test0_1) (Eq.trans z1 (Eq.symm test0_1)) (Eq.trans (Eq.trans z5 z1) (Eq.symm test0_1)) (Eq.trans z7 (Eq.symm z3)) (Eq.symm z3) z0 (Eq.trans z4 z0) (Eq.symm z2) (Eq.symm z6) (Eq.symm z8)
  by_cases test11_14 : T.y3 = T.y6
  · have z0 : T.x0 = T.x4 := moveX G T.e0 T.e2 test11_14
    have z1 : T.x4 = T.x7 := moveX G T.e1 T.e3 test11_14
    have z2 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm z1) (Eq.symm z0))
    exact node11 G T (Eq.symm z0) (Eq.trans (Eq.symm z1) (Eq.symm z0)) (Eq.symm test11_14) z2
  by_cases test11_15 : T.y3 = T.y7
  · have z0 : T.x0 = T.x5 := moveX G T.e0 T.e5 test11_15
    have z1 : T.y4 = T.y0 := moveY G T.e6 T.e15 (Eq.symm z0)
    have z2 : T.x6 = T.x1 := moveX G T.e7 T.e14 z1
    have z3 : T.y5 = T.y1 := moveY G T.e8 T.e13 z2
    exact node18 G T (Eq.symm z0) z2 z1 z3 (Eq.symm test11_15)
  by_cases test11_12 : T.y3 = T.y4
  · have z0 : T.x0 = T.x2 := moveX G T.e0 T.e16 test11_12
    have z1 : T.x4 = T.x6 := moveX G T.e1 T.e7 test11_12
    have z2 : T.y2 = T.y0 := moveY G T.e11 T.e15 (Eq.symm z0)
    have z3 : T.x3 = T.x1 := moveX G T.e10 T.e14 z2
    exact node6 G T (Eq.symm z0) z3 (Eq.symm z1) z2 (Eq.symm test11_12)
  by_cases test11_13 : T.y3 = T.y5
  · have z0 : T.x0 = T.x3 := moveX G T.e0 T.e9 test11_13
    exact node10 G T (Eq.symm z0) (Eq.symm test11_13)
  by_cases test11_10 : T.y3 = T.y2
  · have z0 : T.x4 = T.x3 := moveX G T.e1 T.e10 test11_10
    have z1 : T.y6 = T.y5 := moveY G T.e2 T.e9 z0
    exact node17 G T z0 test11_10 z1
  by_cases test11_9 : T.y3 = T.y1
  · have z0 : T.x4 = T.x2 := moveX G T.e1 T.e12 test11_9
    have z1 : T.y6 = T.y4 := moveY G T.e2 T.e16 z0
    have z2 : T.x7 = T.x6 := moveX G T.e3 T.e7 z1
    have z3 : T.y7 = T.y5 := moveY G T.e4 T.e8 z2
    have z4 : T.x5 = T.x3 := moveX G T.e5 T.e9 z3
    exact node15 G T z0 z4 z2 test11_9 z1 z3
  by_cases test11_8 : T.y3 = T.y0
  · have z0 : T.x4 = T.x1 := moveX G T.e1 T.e14 test11_8
    exact node13 G T z0 test11_8
  by_cases test4_7 : T.x4 = T.x7
  · have z0 : T.y3 = T.y6 := moveY G T.e1 T.e3 test4_7
    have z1 : T.x0 = T.x4 := moveX G T.e0 T.e2 z0
    have z2 : T.y7 = T.y0 := moveY G T.e4 T.e15 (Eq.trans (Eq.symm test4_7) (Eq.symm z1))
    exact node11 G T (Eq.symm z1) (Eq.trans (Eq.symm test4_7) (Eq.symm z1)) (Eq.symm z0) z2
  by_cases test4_5 : T.x4 = T.x5
  · have z0 : T.y6 = T.y7 := moveY G T.e2 T.e5 test4_5
    exact node22 G T (Eq.symm test4_5) (Eq.symm z0)
  by_cases test4_6 : T.x4 = T.x6
  · have z0 : T.y3 = T.y4 := moveY G T.e1 T.e7 test4_6
    have z1 : T.x0 = T.x2 := moveX G T.e0 T.e16 z0
    have z2 : T.y2 = T.y0 := moveY G T.e11 T.e15 (Eq.symm z1)
    have z3 : T.x3 = T.x1 := moveX G T.e10 T.e14 z2
    exact node6 G T (Eq.symm z1) z3 (Eq.symm test4_6) z2 (Eq.symm z0)
  by_cases test4_3 : T.x4 = T.x3
  · have z0 : T.y3 = T.y2 := moveY G T.e1 T.e10 test4_3
    have z1 : T.y6 = T.y5 := moveY G T.e2 T.e9 test4_3
    exact node17 G T test4_3 z0 z1
  by_cases test4_2 : T.x4 = T.x2
  · have z0 : T.y3 = T.y1 := moveY G T.e1 T.e12 test4_2
    have z1 : T.y6 = T.y4 := moveY G T.e2 T.e16 test4_2
    have z2 : T.x7 = T.x6 := moveX G T.e3 T.e7 z1
    have z3 : T.y7 = T.y5 := moveY G T.e4 T.e8 z2
    have z4 : T.x5 = T.x3 := moveX G T.e5 T.e9 z3
    exact node15 G T test4_2 z4 z2 z0 z1 z3
  by_cases test4_1 : T.x4 = T.x1
  · have z0 : T.y3 = T.y0 := moveY G T.e1 T.e14 test4_1
    exact node13 G T test4_1 z0
  by_cases test14_15 : T.y6 = T.y7
  · have z0 : T.x4 = T.x5 := moveX G T.e2 T.e5 test14_15
    exact node22 G T (Eq.symm z0) (Eq.symm test14_15)
  by_cases test14_12 : T.y6 = T.y4
  · have z0 : T.x4 = T.x2 := moveX G T.e2 T.e16 test14_12
    have z1 : T.x7 = T.x6 := moveX G T.e3 T.e7 test14_12
    have z2 : T.y7 = T.y5 := moveY G T.e4 T.e8 z1
    have z3 : T.x5 = T.x3 := moveX G T.e5 T.e9 z2
    have z4 : T.y3 = T.y1 := moveY G T.e1 T.e12 z0
    exact node15 G T z0 z3 z1 z4 test14_12 z2
  by_cases test14_13 : T.y6 = T.y5
  · have z0 : T.x4 = T.x3 := moveX G T.e2 T.e9 test14_13
    have z1 : T.y3 = T.y2 := moveY G T.e1 T.e10 z0
    exact node17 G T z0 z1 test14_13
  by_cases test14_10 : T.y6 = T.y2
  · have z0 : T.x7 = T.x3 := moveX G T.e3 T.e10 test14_10
    exact node27 G T z0 test14_10
  by_cases test14_9 : T.y6 = T.y1
  · have z0 : T.x7 = T.x2 := moveX G T.e3 T.e12 test14_9
    have z1 : T.y7 = T.y2 := moveY G T.e4 T.e11 z0
    exact node26 G T z0 test14_9 z1
  by_cases test14_8 : T.y6 = T.y0
  · have z0 : T.x7 = T.x1 := moveX G T.e3 T.e14 test14_8
    have z1 : T.y7 = T.y1 := moveY G T.e4 T.e13 z0
    exact node25 G T z0 test14_8 z1
  by_cases test7_5 : T.x7 = T.x5
  · have z0 : T.y7 = T.y4 := moveY G T.e4 T.e6 test7_5
    have z1 : T.x5 = T.x2 := moveX G T.e5 T.e16 z0
    have z2 : T.y4 = T.y2 := moveY G T.e6 T.e11 z1
    have z3 : T.x6 = T.x3 := moveX G T.e7 T.e10 z2
    have z4 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans test7_5 z1)
    exact node20 G T z1 z3 (Eq.trans test7_5 z1) z2 z4 (Eq.trans z0 z2)
  by_cases test7_6 : T.x7 = T.x6
  · have z0 : T.y6 = T.y4 := moveY G T.e3 T.e7 test7_6
    have z1 : T.y7 = T.y5 := moveY G T.e4 T.e8 test7_6
    have z2 : T.x5 = T.x3 := moveX G T.e5 T.e9 z1
    have z3 : T.x4 = T.x2 := moveX G T.e2 T.e16 z0
    have z4 : T.y3 = T.y1 := moveY G T.e1 T.e12 z3
    exact node15 G T z3 z2 test7_6 z4 z0 z1
  by_cases test7_3 : T.x7 = T.x3
  · have z0 : T.y6 = T.y2 := moveY G T.e3 T.e10 test7_3
    exact node27 G T test7_3 z0
  by_cases test7_2 : T.x7 = T.x2
  · have z0 : T.y6 = T.y1 := moveY G T.e3 T.e12 test7_2
    have z1 : T.y7 = T.y2 := moveY G T.e4 T.e11 test7_2
    exact node26 G T test7_2 z0 z1
  by_cases test7_1 : T.x7 = T.x1
  · have z0 : T.y6 = T.y0 := moveY G T.e3 T.e14 test7_1
    have z1 : T.y7 = T.y1 := moveY G T.e4 T.e13 test7_1
    exact node25 G T test7_1 z0 z1
  by_cases test15_12 : T.y7 = T.y4
  · have z0 : T.x7 = T.x5 := moveX G T.e4 T.e6 test15_12
    have z1 : T.x5 = T.x2 := moveX G T.e5 T.e16 test15_12
    have z2 : T.y4 = T.y2 := moveY G T.e6 T.e11 z1
    have z3 : T.x6 = T.x3 := moveX G T.e7 T.e10 z2
    have z4 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans z0 z1)
    exact node20 G T z1 z3 (Eq.trans z0 z1) z2 z4 (Eq.trans test15_12 z2)
  by_cases test15_13 : T.y7 = T.y5
  · have z0 : T.x7 = T.x6 := moveX G T.e4 T.e8 test15_13
    have z1 : T.x5 = T.x3 := moveX G T.e5 T.e9 test15_13
    have z2 : T.y6 = T.y4 := moveY G T.e3 T.e7 z0
    have z3 : T.x4 = T.x2 := moveX G T.e2 T.e16 z2
    have z4 : T.y3 = T.y1 := moveY G T.e1 T.e12 z3
    exact node15 G T z3 z1 z0 z4 z2 test15_13
  by_cases test15_10 : T.y7 = T.y2
  · have z0 : T.x7 = T.x2 := moveX G T.e4 T.e11 test15_10
    have z1 : T.y6 = T.y1 := moveY G T.e3 T.e12 z0
    exact node26 G T z0 z1 test15_10
  by_cases test15_9 : T.y7 = T.y1
  · have z0 : T.x7 = T.x1 := moveX G T.e4 T.e13 test15_9
    have z1 : T.y6 = T.y0 := moveY G T.e3 T.e14 z0
    exact node25 G T z0 z1 test15_9
  by_cases test15_8 : T.y7 = T.y0
  · have z0 : T.x7 = T.x0 := moveX G T.e4 T.e15 test15_8
    exact node24 G T z0 test15_8
  by_cases test5_6 : T.x5 = T.x6
  · have z0 : T.y4 = T.y5 := moveY G T.e6 T.e8 test5_6
    have z1 : T.x3 = T.x2 := moveX G T.e9 T.e16 (Eq.symm z0)
    have z2 : T.y2 = T.y1 := moveY G T.e10 T.e12 z1
    have z3 : T.x2 = T.x1 := moveX G T.e11 T.e13 z2
    have z4 : T.y1 = T.y0 := moveY G T.e12 T.e14 z3
    have z5 : T.x1 = T.x0 := moveX G T.e13 T.e15 z4
    have z6 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm z5) (Eq.symm z3)) (Eq.symm z1))
    have z7 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans z6 (Eq.symm z0))
    have z8 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z7 (Eq.symm test5_6))
    exact node2 G T z5 (Eq.trans z3 z5) (Eq.trans (Eq.trans z1 z3) z5) (Eq.trans test5_6 (Eq.symm z7)) (Eq.symm z7) z4 (Eq.trans z2 z4) (Eq.trans z0 (Eq.symm z6)) (Eq.symm z6) (Eq.symm z8)
  by_cases test5_3 : T.x5 = T.x3
  · have z0 : T.y7 = T.y5 := moveY G T.e5 T.e9 test5_3
    have z1 : T.x7 = T.x6 := moveX G T.e4 T.e8 z0
    have z2 : T.y6 = T.y4 := moveY G T.e3 T.e7 z1
    have z3 : T.x4 = T.x2 := moveX G T.e2 T.e16 z2
    have z4 : T.y3 = T.y1 := moveY G T.e1 T.e12 z3
    exact node15 G T z3 test5_3 z1 z4 z2 z0
  by_cases test5_2 : T.x5 = T.x2
  · have z0 : T.y7 = T.y4 := moveY G T.e5 T.e16 test5_2
    have z1 : T.y4 = T.y2 := moveY G T.e6 T.e11 test5_2
    have z2 : T.x6 = T.x3 := moveX G T.e7 T.e10 z1
    have z3 : T.x7 = T.x5 := moveX G T.e4 T.e6 z0
    have z4 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans z3 test5_2)
    exact node20 G T test5_2 z2 (Eq.trans z3 test5_2) z1 z4 (Eq.trans z0 z1)
  by_cases test5_1 : T.x5 = T.x1
  · have z0 : T.y4 = T.y1 := moveY G T.e6 T.e13 test5_1
    have z1 : T.x6 = T.x2 := moveX G T.e7 T.e12 z0
    have z2 : T.y5 = T.y2 := moveY G T.e8 T.e11 z1
    exact node19 G T test5_1 z1 z0 z2
  by_cases test12_13 : T.y4 = T.y5
  · have z0 : T.x5 = T.x6 := moveX G T.e6 T.e8 test12_13
    have z1 : T.x3 = T.x2 := moveX G T.e9 T.e16 (Eq.symm test12_13)
    have z2 : T.y2 = T.y1 := moveY G T.e10 T.e12 z1
    have z3 : T.x2 = T.x1 := moveX G T.e11 T.e13 z2
    have z4 : T.y1 = T.y0 := moveY G T.e12 T.e14 z3
    have z5 : T.x1 = T.x0 := moveX G T.e13 T.e15 z4
    have z6 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm z5) (Eq.symm z3)) (Eq.symm z1))
    have z7 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans z6 (Eq.symm test12_13))
    have z8 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z7 (Eq.symm z0))
    exact node2 G T z5 (Eq.trans z3 z5) (Eq.trans (Eq.trans z1 z3) z5) (Eq.trans z0 (Eq.symm z7)) (Eq.symm z7) z4 (Eq.trans z2 z4) (Eq.trans test12_13 (Eq.symm z6)) (Eq.symm z6) (Eq.symm z8)
  by_cases test12_10 : T.y4 = T.y2
  · have z0 : T.x5 = T.x2 := moveX G T.e6 T.e11 test12_10
    have z1 : T.x6 = T.x3 := moveX G T.e7 T.e10 test12_10
    have z2 : T.y7 = T.y4 := moveY G T.e5 T.e16 z0
    have z3 : T.x7 = T.x5 := moveX G T.e4 T.e6 z2
    have z4 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans z3 z0)
    exact node20 G T z0 z1 (Eq.trans z3 z0) test12_10 z4 (Eq.trans z2 test12_10)
  by_cases test12_9 : T.y4 = T.y1
  · have z0 : T.x5 = T.x1 := moveX G T.e6 T.e13 test12_9
    have z1 : T.x6 = T.x2 := moveX G T.e7 T.e12 test12_9
    have z2 : T.y5 = T.y2 := moveY G T.e8 T.e11 z1
    exact node19 G T z0 z1 test12_9 z2
  by_cases test12_8 : T.y4 = T.y0
  · have z0 : T.x5 = T.x0 := moveX G T.e6 T.e15 test12_8
    have z1 : T.x6 = T.x1 := moveX G T.e7 T.e14 test12_8
    have z2 : T.y5 = T.y1 := moveY G T.e8 T.e13 z1
    have z3 : T.y3 = T.y7 := moveY G T.e0 T.e5 (Eq.symm z0)
    exact node18 G T z0 z1 test12_8 z2 (Eq.symm z3)
  by_cases test6_3 : T.x6 = T.x3
  · have z0 : T.y4 = T.y2 := moveY G T.e7 T.e10 test6_3
    have z1 : T.x5 = T.x2 := moveX G T.e6 T.e11 z0
    have z2 : T.y7 = T.y4 := moveY G T.e5 T.e16 z1
    have z3 : T.x7 = T.x5 := moveX G T.e4 T.e6 z2
    have z4 : T.y6 = T.y1 := moveY G T.e3 T.e12 (Eq.trans z3 z1)
    exact node20 G T z1 test6_3 (Eq.trans z3 z1) z0 z4 (Eq.trans z2 z0)
  by_cases test6_2 : T.x6 = T.x2
  · have z0 : T.y4 = T.y1 := moveY G T.e7 T.e12 test6_2
    have z1 : T.y5 = T.y2 := moveY G T.e8 T.e11 test6_2
    have z2 : T.x5 = T.x1 := moveX G T.e6 T.e13 z0
    exact node19 G T z2 test6_2 z0 z1
  by_cases test6_1 : T.x6 = T.x1
  · have z0 : T.y4 = T.y0 := moveY G T.e7 T.e14 test6_1
    have z1 : T.y5 = T.y1 := moveY G T.e8 T.e13 test6_1
    have z2 : T.x5 = T.x0 := moveX G T.e6 T.e15 z0
    have z3 : T.y3 = T.y7 := moveY G T.e0 T.e5 (Eq.symm z2)
    exact node18 G T z2 test6_1 z0 z1 (Eq.symm z3)
  by_cases test13_10 : T.y5 = T.y2
  · have z0 : T.x6 = T.x2 := moveX G T.e8 T.e11 test13_10
    have z1 : T.y4 = T.y1 := moveY G T.e7 T.e12 z0
    have z2 : T.x5 = T.x1 := moveX G T.e6 T.e13 z1
    exact node19 G T z2 z0 z1 test13_10
  by_cases test13_9 : T.y5 = T.y1
  · have z0 : T.x6 = T.x1 := moveX G T.e8 T.e13 test13_9
    have z1 : T.y4 = T.y0 := moveY G T.e7 T.e14 z0
    have z2 : T.x5 = T.x0 := moveX G T.e6 T.e15 z1
    have z3 : T.y3 = T.y7 := moveY G T.e0 T.e5 (Eq.symm z2)
    exact node18 G T z2 z0 z1 test13_9 (Eq.symm z3)
  by_cases test13_8 : T.y5 = T.y0
  · have z0 : T.x6 = T.x0 := moveX G T.e8 T.e15 test13_8
    exact node23 G T z0 test13_8
  by_cases test3_2 : T.x3 = T.x2
  · have z0 : T.y5 = T.y4 := moveY G T.e9 T.e16 test3_2
    have z1 : T.y2 = T.y1 := moveY G T.e10 T.e12 test3_2
    have z2 : T.x2 = T.x1 := moveX G T.e11 T.e13 z1
    have z3 : T.y1 = T.y0 := moveY G T.e12 T.e14 z2
    have z4 : T.x1 = T.x0 := moveX G T.e13 T.e15 z3
    have z5 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm z4) (Eq.symm z2)) (Eq.symm test3_2))
    have z6 : T.x4 = T.x6 := moveX G T.e1 T.e7 (Eq.trans z5 z0)
    have z7 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.symm z0)
    have z8 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z6 (Eq.symm z7))
    exact node2 G T z4 (Eq.trans z2 z4) (Eq.trans (Eq.trans test3_2 z2) z4) (Eq.trans z7 (Eq.symm z6)) (Eq.symm z6) z3 (Eq.trans z1 z3) (Eq.trans (Eq.symm z0) (Eq.symm z5)) (Eq.symm z5) (Eq.symm z8)
  by_cases test3_1 : T.x3 = T.x1
  · have z0 : T.y2 = T.y0 := moveY G T.e10 T.e14 test3_1
    have z1 : T.x2 = T.x0 := moveX G T.e11 T.e15 z0
    have z2 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.symm z1)
    have z3 : T.x4 = T.x6 := moveX G T.e1 T.e7 z2
    exact node6 G T z1 test3_1 (Eq.symm z3) z0 (Eq.symm z2)
  by_cases test10_9 : T.y2 = T.y1
  · have z0 : T.x3 = T.x2 := moveX G T.e10 T.e12 test10_9
    have z1 : T.x2 = T.x1 := moveX G T.e11 T.e13 test10_9
    have z2 : T.y1 = T.y0 := moveY G T.e12 T.e14 z1
    have z3 : T.x1 = T.x0 := moveX G T.e13 T.e15 z2
    have z4 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm z3) (Eq.symm z1)) (Eq.symm z0))
    have z5 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.symm z3) (Eq.symm z1))
    have z6 : T.x4 = T.x6 := moveX G T.e1 T.e7 z5
    have z7 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z5) z4)
    have z8 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z6 (Eq.symm z7))
    exact node2 G T z3 (Eq.trans z1 z3) (Eq.trans (Eq.trans z0 z1) z3) (Eq.trans z7 (Eq.symm z6)) (Eq.symm z6) z2 (Eq.trans test10_9 z2) (Eq.symm z5) (Eq.symm z4) (Eq.symm z8)
  by_cases test10_8 : T.y2 = T.y0
  · have z0 : T.x3 = T.x1 := moveX G T.e10 T.e14 test10_8
    have z1 : T.x2 = T.x0 := moveX G T.e11 T.e15 test10_8
    have z2 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.symm z1)
    have z3 : T.x4 = T.x6 := moveX G T.e1 T.e7 z2
    exact node6 G T z1 z0 (Eq.symm z3) test10_8 (Eq.symm z2)
  by_cases test2_1 : T.x2 = T.x1
  · have z0 : T.y2 = T.y1 := moveY G T.e11 T.e13 test2_1
    have z1 : T.y1 = T.y0 := moveY G T.e12 T.e14 test2_1
    have z2 : T.x1 = T.x0 := moveX G T.e13 T.e15 z1
    have z3 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.symm z2) (Eq.symm test2_1))
    have z4 : T.x4 = T.x6 := moveX G T.e1 T.e7 z3
    have z5 : T.x3 = T.x2 := moveX G T.e10 T.e12 z0
    have z6 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm z2) (Eq.symm test2_1)) (Eq.symm z5))
    have z7 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z3) z6)
    have z8 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z4 (Eq.symm z7))
    exact node2 G T z2 (Eq.trans test2_1 z2) (Eq.trans (Eq.trans z5 test2_1) z2) (Eq.trans z7 (Eq.symm z4)) (Eq.symm z4) z1 (Eq.trans z0 z1) (Eq.symm z3) (Eq.symm z6) (Eq.symm z8)
  by_cases test9_8 : T.y1 = T.y0
  · have z0 : T.x2 = T.x1 := moveX G T.e12 T.e14 test9_8
    have z1 : T.x1 = T.x0 := moveX G T.e13 T.e15 test9_8
    have z2 : T.y3 = T.y4 := moveY G T.e0 T.e16 (Eq.trans (Eq.symm z1) (Eq.symm z0))
    have z3 : T.x4 = T.x6 := moveX G T.e1 T.e7 z2
    have z4 : T.y2 = T.y1 := moveY G T.e11 T.e13 z0
    have z5 : T.x3 = T.x2 := moveX G T.e10 T.e12 z4
    have z6 : T.y3 = T.y5 := moveY G T.e0 T.e9 (Eq.trans (Eq.trans (Eq.symm z1) (Eq.symm z0)) (Eq.symm z5))
    have z7 : T.x5 = T.x6 := moveX G T.e6 T.e8 (Eq.trans (Eq.symm z2) z6)
    have z8 : T.y6 = T.y7 := moveY G T.e2 T.e5 (Eq.trans z3 (Eq.symm z7))
    exact node2 G T z1 (Eq.trans z0 z1) (Eq.trans (Eq.trans z5 z0) z1) (Eq.trans z7 (Eq.symm z3)) (Eq.symm z3) test9_8 (Eq.trans z4 test9_8) (Eq.symm z2) (Eq.symm z6) (Eq.symm z8)
  right
  refine ⟨?_, ?_⟩
  · constructor <;> simp_all [List.nodup_cons]
  refine ⟨T.x0, [(T.x0, T.y3), (T.x4, T.y6), (T.x7, T.y7), (T.x5, T.y4), (T.x6, T.y5), (T.x3, T.y2), (T.x2, T.y1), (T.x1, T.y0)], ?_, ?_, ?_, by change 8 ∈ ([1,2,4,8] : List Nat); decide⟩
  · exact (Trace.step (by decide : (1 : Fin 3) ≠ 0) (transport G T.e0 rfl rfl) (transport G T.e1 rfl rfl) (Trace.step (by decide : (1 : Fin 3) ≠ 0) (transport G T.e2 rfl rfl) (transport G T.e3 rfl rfl) (Trace.step (by decide : (2 : Fin 3) ≠ 1) (transport G T.e4 rfl rfl) (transport G T.e5 rfl rfl) (Trace.step (by decide : (2 : Fin 3) ≠ 0) (transport G T.e6 rfl rfl) (transport G T.e7 rfl rfl) (Trace.step (by decide : (2 : Fin 3) ≠ 1) (transport G T.e8 rfl rfl) (transport G T.e9 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e10 rfl rfl) (transport G T.e11 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e12 rfl rfl) (transport G T.e13 rfl rfl) (Trace.step (by decide : (0 : Fin 3) ≠ 2) (transport G T.e14 rfl rfl) (transport G T.e15 rfl rfl) (Trace.nil _)))))))))
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]
  · simp_all only [List.map_cons, List.map_nil, List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, and_true, true_and, not_false_eq_true, Prod.fst, Prod.snd]

/-- Any proper same-side collision forces a cycle of 2, 4 or 8 edges. -/
theorem rigidity : HasSmallerCircuit G ∨ (InjectivePlacement G T ∧ HasShortCircuit G) :=
  node28 G T

/-- All colored homomorphic images of the chart have a simple short circuit. -/
theorem image_has_short_circuit : HasShortCircuit G :=
  (rigidity G T).elim (short_of_smaller G) (fun h => h.2)

#print axioms rigidity
#print axioms image_has_short_circuit

end Erdos64.HexTheta
