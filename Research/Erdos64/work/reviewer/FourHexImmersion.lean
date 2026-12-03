import Mathlib.Combinatorics.SimpleGraph.Bipartite
import Mathlib.Combinatorics.SimpleGraph.Paths

/-! An arbitrary locally injective map from the four indicated hexagons into a
simple bipartite graph forces a simple 4-, 8-, or 16-cycle. No finiteness or
degree hypothesis on the target is required. -/
namespace Erdos64.FourHex
open SimpleGraph

/-- The four hexagons of the honeycomb at coordinates (0,0),(0,1),(1,0),(0,2).
Their cyclic walks are 0-11-4-12-1-8, 1-12-5-13-2-9, 4-15-7-16-5-12,
and 2-13-6-14-3-10. The second is the central hexagon. -/
abbrev chart : SimpleGraph (Fin 17) := SimpleGraph.fromRel (fun i j =>
    (i,j) ∈ ([(0,8), (0,11), (1,8), (1,9), (1,12), (2,9), (2,10), (2,13), (3,10), (3,14), (4,11), (4,12), (4,15), (5,12), (5,13), (5,16), (6,13), (6,14), (7,15), (7,16)] : List (Fin 17 × Fin 17)))

variable {V : Type*} {G : SimpleGraph V}

def Short (G : SimpleGraph V) : Prop :=
  ∃ (u : V) (w : G.Walk u u), w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16)

private theorem poly4 {v0 v1 v2 v3 : V} (e0 : G.Adj v0 v1) (e1 : G.Adj v1 v2) (e2 : G.Adj v2 v3) (e3 : G.Adj v3 v0)
    (distinct : [v1, v2, v3, v0].Nodup) : Short G := by
  let w : G.Walk v0 v0 := (.cons e0 (.cons e1 (.cons e2 (.cons e3 .nil))))
  refine ⟨_, w, Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨(Walk.isPath_def _).mpr ?_, ?_⟩, Or.inl rfl⟩
  · exact distinct
  · change 3 ≤ 4
    decide

private theorem poly8 {v0 v1 v2 v3 v4 v5 v6 v7 : V} (e0 : G.Adj v0 v1) (e1 : G.Adj v1 v2) (e2 : G.Adj v2 v3) (e3 : G.Adj v3 v4) (e4 : G.Adj v4 v5) (e5 : G.Adj v5 v6) (e6 : G.Adj v6 v7) (e7 : G.Adj v7 v0)
    (distinct : [v1, v2, v3, v4, v5, v6, v7, v0].Nodup) : Short G := by
  let w : G.Walk v0 v0 := (.cons e0 (.cons e1 (.cons e2 (.cons e3 (.cons e4 (.cons e5 (.cons e6 (.cons e7 .nil))))))))
  refine ⟨_, w, Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨(Walk.isPath_def _).mpr ?_, ?_⟩, Or.inr (Or.inl rfl)⟩
  · exact distinct
  · change 3 ≤ 8
    decide

private theorem poly16 {v0 v1 v2 v3 v4 v5 v6 v7 v8 v9 v10 v11 v12 v13 v14 v15 : V} (e0 : G.Adj v0 v1) (e1 : G.Adj v1 v2) (e2 : G.Adj v2 v3) (e3 : G.Adj v3 v4) (e4 : G.Adj v4 v5) (e5 : G.Adj v5 v6) (e6 : G.Adj v6 v7) (e7 : G.Adj v7 v8) (e8 : G.Adj v8 v9) (e9 : G.Adj v9 v10) (e10 : G.Adj v10 v11) (e11 : G.Adj v11 v12) (e12 : G.Adj v12 v13) (e13 : G.Adj v13 v14) (e14 : G.Adj v14 v15) (e15 : G.Adj v15 v0)
    (distinct : [v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v0].Nodup) : Short G := by
  let w : G.Walk v0 v0 := (.cons e0 (.cons e1 (.cons e2 (.cons e3 (.cons e4 (.cons e5 (.cons e6 (.cons e7 (.cons e8 (.cons e9 (.cons e10 (.cons e11 (.cons e12 (.cons e13 (.cons e14 (.cons e15 .nil))))))))))))))))
  refine ⟨_, w, Walk.isCycle_iff_isPath_tail_and_le_length.mpr ⟨(Walk.isPath_def _).mpr ?_, ?_⟩, Or.inr (Or.inr rfl)⟩
  · exact distinct
  · change 3 ≤ 16
    decide

private theorem fourth {a b c d : V} (ab : G.Adj a b) (bc : G.Adj b c)
    (cd : G.Adj c d) (da : G.Adj d a) (ac : a ≠ c) (bd : b ≠ d) : Short G :=
  poly4 ab bc cd da (by simp [List.nodup_cons, ab.ne.symm, bc.ne, cd.ne,
                               da.ne, ac.symm, bd])

private theorem fin2eq {a b c : Fin 2} (a1 : a ≠ b) (a2 : b ≠ c) : a = c := by omega

set_option maxHeartbeats 1200000 in
/-- Every locally injective graph homomorphism of the four-face chart into a
bipartite simple graph supplies a physical simple cycle of length 4, 8 or 16. -/
theorem immersion_has_cycle (bip : G.IsBipartite) (f : chart →g G)
    (localInj : ∀ u, Set.InjOn f (chart.neighborSet u)) : Short G := by
  classical
  by_contra no
  obtain ⟨colour⟩ := bip
  have d2 {a b c : Fin 17} (ab : chart.Adj a b) (bc : chart.Adj b c)
      (ac : a ≠ c) : f a ≠ f c :=
    fun eq => ac (localInj b ab.symm bc eq)
  have d4 {a b c d e : Fin 17} (ab : chart.Adj a b) (bc : chart.Adj b c)
      (cd : chart.Adj c d) (de : chart.Adj d e) (ac : a ≠ c) (bd : b ≠ d) :
      f a ≠ f e := by
    intro h
    exact no (fourth (f.map_adj ab) (f.map_adj bc) (f.map_adj cd)
      (h ▸ f.map_adj de : G.Adj (f d) (f a)) (d2 ab bc ac) (d2 bc cd bd))

  have e0_8 : chart.Adj 0 8 := by decide
  have e0_11 : chart.Adj 0 11 := by decide
  have e1_8 : chart.Adj 1 8 := by decide
  have e1_9 : chart.Adj 1 9 := by decide
  have e1_12 : chart.Adj 1 12 := by decide
  have e2_9 : chart.Adj 2 9 := by decide
  have e2_10 : chart.Adj 2 10 := by decide
  have e2_13 : chart.Adj 2 13 := by decide
  have e3_10 : chart.Adj 3 10 := by decide
  have e3_14 : chart.Adj 3 14 := by decide
  have e4_11 : chart.Adj 4 11 := by decide
  have e4_12 : chart.Adj 4 12 := by decide
  have e4_15 : chart.Adj 4 15 := by decide
  have e5_12 : chart.Adj 5 12 := by decide
  have e5_13 : chart.Adj 5 13 := by decide
  have e5_16 : chart.Adj 5 16 := by decide
  have e6_13 : chart.Adj 6 13 := by decide
  have e6_14 : chart.Adj 6 14 := by decide
  have e7_15 : chart.Adj 7 15 := by decide
  have e7_16 : chart.Adj 7 16 := by decide
  have col1 : colour (f 0) = colour (f 1) := (fin2eq (colour.valid (f.map_adj e0_8)) (colour.valid (f.map_adj e1_8.symm)))
  have col2 : colour (f 0) = colour (f 2) := (fin2eq (colour.valid (f.map_adj e0_8)) (colour.valid (f.map_adj e1_8.symm))).trans (fin2eq (colour.valid (f.map_adj e1_9)) (colour.valid (f.map_adj e2_9.symm)))
  have col3 : colour (f 0) = colour (f 3) := (((fin2eq (colour.valid (f.map_adj e0_8)) (colour.valid (f.map_adj e1_8.symm))).trans (fin2eq (colour.valid (f.map_adj e1_9)) (colour.valid (f.map_adj e2_9.symm)))).trans (fin2eq (colour.valid (f.map_adj e2_10)) (colour.valid (f.map_adj e3_10.symm))))
  have col4 : colour (f 0) = colour (f 4) := (fin2eq (colour.valid (f.map_adj e0_11)) (colour.valid (f.map_adj e4_11.symm)))
  have col5 : colour (f 0) = colour (f 5) := (fin2eq (colour.valid (f.map_adj e0_8)) (colour.valid (f.map_adj e1_8.symm))).trans (fin2eq (colour.valid (f.map_adj e1_12)) (colour.valid (f.map_adj e5_12.symm)))
  have col6 : colour (f 0) = colour (f 6) := (((fin2eq (colour.valid (f.map_adj e0_8)) (colour.valid (f.map_adj e1_8.symm))).trans (fin2eq (colour.valid (f.map_adj e1_9)) (colour.valid (f.map_adj e2_9.symm)))).trans (fin2eq (colour.valid (f.map_adj e2_13)) (colour.valid (f.map_adj e6_13.symm))))
  have col7 : colour (f 0) = colour (f 7) := (fin2eq (colour.valid (f.map_adj e0_11)) (colour.valid (f.map_adj e4_11.symm))).trans (fin2eq (colour.valid (f.map_adj e4_15)) (colour.valid (f.map_adj e7_15.symm)))
  have col9 : colour (f 8) = colour (f 9) := (fin2eq (colour.valid (f.map_adj e1_8.symm)) (colour.valid (f.map_adj e1_9)))
  have col10 : colour (f 8) = colour (f 10) := (fin2eq (colour.valid (f.map_adj e1_8.symm)) (colour.valid (f.map_adj e1_9))).trans (fin2eq (colour.valid (f.map_adj e2_9.symm)) (colour.valid (f.map_adj e2_10)))
  have col11 : colour (f 8) = colour (f 11) := (fin2eq (colour.valid (f.map_adj e0_8.symm)) (colour.valid (f.map_adj e0_11)))
  have col12 : colour (f 8) = colour (f 12) := (fin2eq (colour.valid (f.map_adj e1_8.symm)) (colour.valid (f.map_adj e1_12)))
  have col13 : colour (f 8) = colour (f 13) := (fin2eq (colour.valid (f.map_adj e1_8.symm)) (colour.valid (f.map_adj e1_9))).trans (fin2eq (colour.valid (f.map_adj e2_9.symm)) (colour.valid (f.map_adj e2_13)))
  have col14 : colour (f 8) = colour (f 14) := (((fin2eq (colour.valid (f.map_adj e1_8.symm)) (colour.valid (f.map_adj e1_9))).trans (fin2eq (colour.valid (f.map_adj e2_9.symm)) (colour.valid (f.map_adj e2_10)))).trans (fin2eq (colour.valid (f.map_adj e3_10.symm)) (colour.valid (f.map_adj e3_14))))
  have col15 : colour (f 8) = colour (f 15) := (fin2eq (colour.valid (f.map_adj e0_8.symm)) (colour.valid (f.map_adj e0_11))).trans (fin2eq (colour.valid (f.map_adj e4_11.symm)) (colour.valid (f.map_adj e4_15)))
  have col16 : colour (f 8) = colour (f 16) := (fin2eq (colour.valid (f.map_adj e1_8.symm)) (colour.valid (f.map_adj e1_12))).trans (fin2eq (colour.valid (f.map_adj e5_12.symm)) (colour.valid (f.map_adj e5_16)))
  have opp {a b : Fin 17} (ea : colour (f 0) = colour (f a))
      (eb : colour (f 8) = colour (f b)) : f a ≠ f b := fun h =>
    (colour.valid (f.map_adj e0_8)) (ea.trans ((congrArg colour h).trans eb.symm))
  have n0_1 : f 0 ≠ f 1 := d2 e0_8 e1_8.symm (by decide)
  have n0_2 : f 0 ≠ f 2 := d4 e0_8 e1_8.symm e1_9 e2_9.symm (by decide) (by decide)
  have n0_4 : f 0 ≠ f 4 := d2 e0_11 e4_11.symm (by decide)
  have n0_5 : f 0 ≠ f 5 := d4 e0_8 e1_8.symm e1_12 e5_12.symm (by decide) (by decide)
  have n0_7 : f 0 ≠ f 7 := d4 e0_11 e4_11.symm e4_15 e7_15.symm (by decide) (by decide)
  have n1_2 : f 1 ≠ f 2 := d2 e1_9 e2_9.symm (by decide)
  have n1_3 : f 1 ≠ f 3 := d4 e1_9 e2_9.symm e2_10 e3_10.symm (by decide) (by decide)
  have n1_4 : f 1 ≠ f 4 := d2 e1_12 e4_12.symm (by decide)
  have n1_5 : f 1 ≠ f 5 := d2 e1_12 e5_12.symm (by decide)
  have n1_6 : f 1 ≠ f 6 := d4 e1_9 e2_9.symm e2_13 e6_13.symm (by decide) (by decide)
  have n1_7 : f 1 ≠ f 7 := d4 e1_12 e4_12.symm e4_15 e7_15.symm (by decide) (by decide)
  have n2_3 : f 2 ≠ f 3 := d2 e2_10 e3_10.symm (by decide)
  have n2_4 : f 2 ≠ f 4 := d4 e2_9 e1_9.symm e1_12 e4_12.symm (by decide) (by decide)
  have n2_5 : f 2 ≠ f 5 := d2 e2_13 e5_13.symm (by decide)
  have n2_6 : f 2 ≠ f 6 := d2 e2_13 e6_13.symm (by decide)
  have n2_7 : f 2 ≠ f 7 := d4 e2_13 e5_13.symm e5_16 e7_16.symm (by decide) (by decide)
  have n3_5 : f 3 ≠ f 5 := d4 e3_10 e2_10.symm e2_13 e5_13.symm (by decide) (by decide)
  have n3_6 : f 3 ≠ f 6 := d2 e3_14 e6_14.symm (by decide)
  have n4_5 : f 4 ≠ f 5 := d2 e4_12 e5_12.symm (by decide)
  have n4_6 : f 4 ≠ f 6 := d4 e4_12 e5_12.symm e5_13 e6_13.symm (by decide) (by decide)
  have n4_7 : f 4 ≠ f 7 := d2 e4_15 e7_15.symm (by decide)
  have n5_6 : f 5 ≠ f 6 := d2 e5_13 e6_13.symm (by decide)
  have n5_7 : f 5 ≠ f 7 := d2 e5_16 e7_16.symm (by decide)
  have n6_7 : f 6 ≠ f 7 := d4 e6_13 e5_13.symm e5_16 e7_16.symm (by decide) (by decide)
  have n8_9 : f 8 ≠ f 9 := d2 e1_8.symm e1_9 (by decide)
  have n8_10 : f 8 ≠ f 10 := d4 e1_8.symm e1_9 e2_9.symm e2_10 (by decide) (by decide)
  have n8_11 : f 8 ≠ f 11 := d2 e0_8.symm e0_11 (by decide)
  have n8_12 : f 8 ≠ f 12 := d2 e1_8.symm e1_12 (by decide)
  have n8_13 : f 8 ≠ f 13 := d4 e1_8.symm e1_9 e2_9.symm e2_13 (by decide) (by decide)
  have n8_15 : f 8 ≠ f 15 := d4 e0_8.symm e0_11 e4_11.symm e4_15 (by decide) (by decide)
  have n8_16 : f 8 ≠ f 16 := d4 e1_8.symm e1_12 e5_12.symm e5_16 (by decide) (by decide)
  have n9_10 : f 9 ≠ f 10 := d2 e2_9.symm e2_10 (by decide)
  have n9_11 : f 9 ≠ f 11 := d4 e1_9.symm e1_8 e0_8.symm e0_11 (by decide) (by decide)
  have n9_12 : f 9 ≠ f 12 := d2 e1_9.symm e1_12 (by decide)
  have n9_13 : f 9 ≠ f 13 := d2 e2_9.symm e2_13 (by decide)
  have n9_14 : f 9 ≠ f 14 := d4 e2_9.symm e2_10 e3_10.symm e3_14 (by decide) (by decide)
  have n9_15 : f 9 ≠ f 15 := d4 e1_9.symm e1_12 e4_12.symm e4_15 (by decide) (by decide)
  have n9_16 : f 9 ≠ f 16 := d4 e1_9.symm e1_12 e5_12.symm e5_16 (by decide) (by decide)
  have n10_12 : f 10 ≠ f 12 := d4 e2_10.symm e2_9 e1_9.symm e1_12 (by decide) (by decide)
  have n10_13 : f 10 ≠ f 13 := d2 e2_10.symm e2_13 (by decide)
  have n10_14 : f 10 ≠ f 14 := d2 e3_10.symm e3_14 (by decide)
  have n10_16 : f 10 ≠ f 16 := d4 e2_10.symm e2_13 e5_13.symm e5_16 (by decide) (by decide)
  have n11_12 : f 11 ≠ f 12 := d2 e4_11.symm e4_12 (by decide)
  have n11_13 : f 11 ≠ f 13 := d4 e4_11.symm e4_12 e5_12.symm e5_13 (by decide) (by decide)
  have n11_15 : f 11 ≠ f 15 := d2 e4_11.symm e4_15 (by decide)
  have n11_16 : f 11 ≠ f 16 := d4 e4_11.symm e4_12 e5_12.symm e5_16 (by decide) (by decide)
  have n12_13 : f 12 ≠ f 13 := d2 e5_12.symm e5_13 (by decide)
  have n12_14 : f 12 ≠ f 14 := d4 e5_12.symm e5_13 e6_13.symm e6_14 (by decide) (by decide)
  have n12_15 : f 12 ≠ f 15 := d2 e4_12.symm e4_15 (by decide)
  have n12_16 : f 12 ≠ f 16 := d2 e5_12.symm e5_16 (by decide)
  have n13_14 : f 13 ≠ f 14 := d2 e6_13.symm e6_14 (by decide)
  have n13_15 : f 13 ≠ f 15 := d4 e5_13.symm e5_12 e4_12.symm e4_15 (by decide) (by decide)
  have n13_16 : f 13 ≠ f 16 := d2 e5_13.symm e5_16 (by decide)
  have n14_16 : f 14 ≠ f 16 := d4 e6_14.symm e6_13 e5_13.symm e5_16 (by decide) (by decide)
  have n15_16 : f 15 ≠ f 16 := d2 e7_15.symm e7_16 (by decide)
  by_cases h3_0 : f 3 = f 0
  ·
    by_cases h14_8 : f 14 = f 8
    ·
      apply no
      apply poly8 (f.map_adj e0_8) (f.map_adj e1_8.symm) (f.map_adj e1_12) (f.map_adj e5_12.symm) (f.map_adj e5_13) (f.map_adj e2_13.symm) (f.map_adj e2_10) (by simpa only [h3_0, h14_8] using (f.map_adj e3_10.symm))
      simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
      exact ⟨⟨(Ne.symm (opp col1 rfl)), n8_12, (Ne.symm (opp col5 rfl)), n8_13, (Ne.symm (opp col2 rfl)), n8_10, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col1 col12), n1_5, (opp col1 col13), n1_2, (opp col1 col10), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col5 col12)), n12_13, (Ne.symm (opp col2 col12)), (Ne.symm n10_12), (Ne.symm (opp rfl col12))⟩, ⟨(opp col5 col13), (Ne.symm n2_5), (opp col5 col10), (Ne.symm n0_5)⟩, ⟨(Ne.symm (opp col2 col13)), (Ne.symm n10_13), (Ne.symm (opp rfl col13))⟩, ⟨(opp col2 col10), (Ne.symm n0_2)⟩, (Ne.symm (opp rfl col10))⟩
    ·
      have n8_14 := Ne.symm h14_8
      apply no
      apply poly8 (f.map_adj e0_8) (f.map_adj e1_8.symm) (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_13) (f.map_adj e6_13.symm) (f.map_adj e6_14) (by simpa only [h3_0] using (f.map_adj e3_14.symm))
      simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
      exact ⟨⟨(Ne.symm (opp col1 rfl)), n8_9, (Ne.symm (opp col2 rfl)), n8_13, (Ne.symm (opp col6 rfl)), n8_14, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col1 col9), n1_2, (opp col1 col13), n1_6, (opp col1 col14), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col2 col9)), n9_13, (Ne.symm (opp col6 col9)), n9_14, (Ne.symm (opp rfl col9))⟩, ⟨(opp col2 col13), n2_6, (opp col2 col14), (Ne.symm n0_2)⟩, ⟨(Ne.symm (opp col6 col13)), n13_14, (Ne.symm (opp rfl col13))⟩, ⟨(opp col6 col14), (by simpa only [h3_0] using (Ne.symm n3_6))⟩, (Ne.symm (opp rfl col14))⟩
  ·
    have n0_3 := Ne.symm h3_0
    by_cases h6_0 : f 6 = f 0
    ·
      by_cases h14_8 : f 14 = f 8
      ·
        apply no
        apply poly8 (f.map_adj e0_11) (f.map_adj e4_11.symm) (f.map_adj e4_12) (f.map_adj e1_12.symm) (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_13) (by simpa only [h6_0, h14_8] using (f.map_adj e6_13.symm))
        simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
        exact ⟨⟨(Ne.symm (opp col4 col11)), n11_12, (Ne.symm (opp col1 col11)), (Ne.symm n9_11), (Ne.symm (opp col2 col11)), n11_13, (Ne.symm (opp rfl col11))⟩, ⟨(opp col4 col12), (Ne.symm n1_4), (opp col4 col9), (Ne.symm n2_4), (opp col4 col13), (Ne.symm n0_4)⟩, ⟨(Ne.symm (opp col1 col12)), (Ne.symm n9_12), (Ne.symm (opp col2 col12)), n12_13, (Ne.symm (opp rfl col12))⟩, ⟨(opp col1 col9), n1_2, (opp col1 col13), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col2 col9)), n9_13, (Ne.symm (opp rfl col9))⟩, ⟨(opp col2 col13), (Ne.symm n0_2)⟩, (Ne.symm (opp rfl col13))⟩
      ·
        have n8_14 := Ne.symm h14_8
        apply no
        apply poly8 (f.map_adj e0_8) (f.map_adj e1_8.symm) (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_10) (f.map_adj e3_10.symm) (f.map_adj e3_14) (by simpa only [h6_0] using (f.map_adj e6_14.symm))
        simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
        exact ⟨⟨(Ne.symm (opp col1 rfl)), n8_9, (Ne.symm (opp col2 rfl)), n8_10, (Ne.symm (opp col3 rfl)), n8_14, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col1 col9), n1_2, (opp col1 col10), n1_3, (opp col1 col14), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col2 col9)), n9_10, (Ne.symm (opp col3 col9)), n9_14, (Ne.symm (opp rfl col9))⟩, ⟨(opp col2 col10), n2_3, (opp col2 col14), (Ne.symm n0_2)⟩, ⟨(Ne.symm (opp col3 col10)), n10_14, (Ne.symm (opp rfl col10))⟩, ⟨(opp col3 col14), (Ne.symm n0_3)⟩, (Ne.symm (opp rfl col14))⟩
    ·
      have n0_6 := Ne.symm h6_0
      by_cases h14_8 : f 14 = f 8
      ·
        apply no
        apply poly8 (f.map_adj e0_8) (by simpa only [h14_8] using (f.map_adj e6_14.symm)) (f.map_adj e6_13) (f.map_adj e5_13.symm) (f.map_adj e5_12) (f.map_adj e4_12.symm) (f.map_adj e4_11) (f.map_adj e0_11.symm)
        simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
        exact ⟨⟨(Ne.symm (opp col6 rfl)), n8_13, (Ne.symm (opp col5 rfl)), n8_12, (Ne.symm (opp col4 rfl)), n8_11, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col6 col13), (Ne.symm n5_6), (opp col6 col12), (Ne.symm n4_6), (opp col6 col11), (Ne.symm n0_6)⟩, ⟨(Ne.symm (opp col5 col13)), (Ne.symm n12_13), (Ne.symm (opp col4 col13)), (Ne.symm n11_13), (Ne.symm (opp rfl col13))⟩, ⟨(opp col5 col12), (Ne.symm n4_5), (opp col5 col11), (Ne.symm n0_5)⟩, ⟨(Ne.symm (opp col4 col12)), (Ne.symm n11_12), (Ne.symm (opp rfl col12))⟩, ⟨(opp col4 col11), (Ne.symm n0_4)⟩, (Ne.symm (opp rfl col11))⟩
      ·
        have n8_14 := Ne.symm h14_8
        by_cases h15_10 : f 15 = f 10
        ·
          apply no
          apply poly8 (f.map_adj e0_8) (f.map_adj e1_8.symm) (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_10) (by simpa only [h15_10] using (f.map_adj e4_15.symm)) (f.map_adj e4_11) (f.map_adj e0_11.symm)
          simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
          exact ⟨⟨(Ne.symm (opp col1 rfl)), n8_9, (Ne.symm (opp col2 rfl)), n8_10, (Ne.symm (opp col4 rfl)), n8_11, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col1 col9), n1_2, (opp col1 col10), n1_4, (opp col1 col11), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col2 col9)), n9_10, (Ne.symm (opp col4 col9)), n9_11, (Ne.symm (opp rfl col9))⟩, ⟨(opp col2 col10), n2_4, (opp col2 col11), (Ne.symm n0_2)⟩, ⟨(Ne.symm (opp col4 col10)), (by simpa only [h15_10] using (Ne.symm n11_15)), (Ne.symm (opp rfl col10))⟩, ⟨(opp col4 col11), (Ne.symm n0_4)⟩, (Ne.symm (opp rfl col11))⟩
        ·
          have n10_15 := Ne.symm h15_10
          by_cases h11_10 : f 11 = f 10
          ·
            apply no
            apply poly8 (f.map_adj e0_8) (f.map_adj e1_8.symm) (f.map_adj e1_12) (f.map_adj e5_12.symm) (f.map_adj e5_13) (f.map_adj e2_13.symm) (f.map_adj e2_10) (by simpa only [h11_10] using (f.map_adj e0_11.symm))
            simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
            exact ⟨⟨(Ne.symm (opp col1 rfl)), n8_12, (Ne.symm (opp col5 rfl)), n8_13, (Ne.symm (opp col2 rfl)), n8_10, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col1 col12), n1_5, (opp col1 col13), n1_2, (opp col1 col10), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col5 col12)), n12_13, (Ne.symm (opp col2 col12)), (Ne.symm n10_12), (Ne.symm (opp rfl col12))⟩, ⟨(opp col5 col13), (Ne.symm n2_5), (opp col5 col10), (Ne.symm n0_5)⟩, ⟨(Ne.symm (opp col2 col13)), (Ne.symm n10_13), (Ne.symm (opp rfl col13))⟩, ⟨(opp col2 col10), (Ne.symm n0_2)⟩, (Ne.symm (opp rfl col10))⟩
          ·
            have n10_11 := Ne.symm h11_10
            by_cases h7_3 : f 7 = f 3
            ·
              apply no
              apply poly8 (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_10) (f.map_adj e3_10.symm) (by simpa only [h7_3] using (f.map_adj e7_15)) (f.map_adj e4_15.symm) (f.map_adj e4_12) (f.map_adj e1_12.symm)
              simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
              exact ⟨⟨(Ne.symm (opp col2 col9)), n9_10, (Ne.symm (opp col3 col9)), n9_15, (Ne.symm (opp col4 col9)), n9_12, (Ne.symm (opp col1 col9))⟩, ⟨(opp col2 col10), n2_3, (opp col2 col15), n2_4, (opp col2 col12), (Ne.symm n1_2)⟩, ⟨(Ne.symm (opp col3 col10)), n10_15, (Ne.symm (opp col4 col10)), n10_12, (Ne.symm (opp col1 col10))⟩, ⟨(opp col3 col15), (by simpa only [h7_3] using (Ne.symm n4_7)), (opp col3 col12), (Ne.symm n1_3)⟩, ⟨(Ne.symm (opp col4 col15)), (Ne.symm n12_15), (Ne.symm (opp col1 col15))⟩, ⟨(opp col4 col12), (Ne.symm n1_4)⟩, (Ne.symm (opp col1 col12))⟩
            ·
              have n3_7 := Ne.symm h7_3
              by_cases h4_3 : f 4 = f 3
              ·
                apply no
                apply poly8 (f.map_adj e0_8) (f.map_adj e1_8.symm) (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_10) (f.map_adj e3_10.symm) (by simpa only [h4_3] using (f.map_adj e4_11)) (f.map_adj e0_11.symm)
                simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
                exact ⟨⟨(Ne.symm (opp col1 rfl)), n8_9, (Ne.symm (opp col2 rfl)), n8_10, (Ne.symm (opp col3 rfl)), n8_11, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col1 col9), n1_2, (opp col1 col10), n1_3, (opp col1 col11), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col2 col9)), n9_10, (Ne.symm (opp col3 col9)), n9_11, (Ne.symm (opp rfl col9))⟩, ⟨(opp col2 col10), n2_3, (opp col2 col11), (Ne.symm n0_2)⟩, ⟨(Ne.symm (opp col3 col10)), n10_11, (Ne.symm (opp rfl col10))⟩, ⟨(opp col3 col11), (Ne.symm n0_3)⟩, (Ne.symm (opp rfl col11))⟩
              ·
                have n3_4 := Ne.symm h4_3
                by_cases h15_14 : f 15 = f 14
                ·
                  apply no
                  apply poly8 (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_10) (f.map_adj e3_10.symm) (f.map_adj e3_14) (by simpa only [h15_14] using (f.map_adj e4_15.symm)) (f.map_adj e4_12) (f.map_adj e1_12.symm)
                  simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
                  exact ⟨⟨(Ne.symm (opp col2 col9)), n9_10, (Ne.symm (opp col3 col9)), n9_14, (Ne.symm (opp col4 col9)), n9_12, (Ne.symm (opp col1 col9))⟩, ⟨(opp col2 col10), n2_3, (opp col2 col14), n2_4, (opp col2 col12), (Ne.symm n1_2)⟩, ⟨(Ne.symm (opp col3 col10)), n10_14, (Ne.symm (opp col4 col10)), n10_12, (Ne.symm (opp col1 col10))⟩, ⟨(opp col3 col14), n3_4, (opp col3 col12), (Ne.symm n1_3)⟩, ⟨(Ne.symm (opp col4 col14)), (Ne.symm n12_14), (Ne.symm (opp col1 col14))⟩, ⟨(opp col4 col12), (Ne.symm n1_4)⟩, (Ne.symm (opp col1 col12))⟩
                ·
                  have n14_15 := Ne.symm h15_14
                  by_cases h14_11 : f 14 = f 11
                  ·
                    apply no
                    apply poly8 (f.map_adj e0_8) (f.map_adj e1_8.symm) (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_10) (f.map_adj e3_10.symm) (by simpa only [h14_11] using (f.map_adj e3_14)) (f.map_adj e0_11.symm)
                    simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
                    exact ⟨⟨(Ne.symm (opp col1 rfl)), n8_9, (Ne.symm (opp col2 rfl)), n8_10, (Ne.symm (opp col3 rfl)), n8_11, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col1 col9), n1_2, (opp col1 col10), n1_3, (opp col1 col11), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col2 col9)), n9_10, (Ne.symm (opp col3 col9)), n9_11, (Ne.symm (opp rfl col9))⟩, ⟨(opp col2 col10), n2_3, (opp col2 col11), (Ne.symm n0_2)⟩, ⟨(Ne.symm (opp col3 col10)), n10_11, (Ne.symm (opp rfl col10))⟩, ⟨(opp col3 col11), (Ne.symm n0_3)⟩, (Ne.symm (opp rfl col11))⟩
                  ·
                    have n11_14 := Ne.symm h14_11
                    apply no
                    apply poly16 (f.map_adj e0_8) (f.map_adj e1_8.symm) (f.map_adj e1_9) (f.map_adj e2_9.symm) (f.map_adj e2_10) (f.map_adj e3_10.symm) (f.map_adj e3_14) (f.map_adj e6_14.symm) (f.map_adj e6_13) (f.map_adj e5_13.symm) (f.map_adj e5_16) (f.map_adj e7_16.symm) (f.map_adj e7_15) (f.map_adj e4_15.symm) (f.map_adj e4_11) (f.map_adj e0_11.symm)
                    simp only [List.nodup_cons, List.nodup_nil, List.mem_cons, List.not_mem_nil, or_false, not_or, not_false_eq_true, and_true]
                    exact ⟨⟨(Ne.symm (opp col1 rfl)), n8_9, (Ne.symm (opp col2 rfl)), n8_10, (Ne.symm (opp col3 rfl)), n8_14, (Ne.symm (opp col6 rfl)), n8_13, (Ne.symm (opp col5 rfl)), n8_16, (Ne.symm (opp col7 rfl)), n8_15, (Ne.symm (opp col4 rfl)), n8_11, (Ne.symm (opp rfl rfl))⟩, ⟨(opp col1 col9), n1_2, (opp col1 col10), n1_3, (opp col1 col14), n1_6, (opp col1 col13), n1_5, (opp col1 col16), n1_7, (opp col1 col15), n1_4, (opp col1 col11), (Ne.symm n0_1)⟩, ⟨(Ne.symm (opp col2 col9)), n9_10, (Ne.symm (opp col3 col9)), n9_14, (Ne.symm (opp col6 col9)), n9_13, (Ne.symm (opp col5 col9)), n9_16, (Ne.symm (opp col7 col9)), n9_15, (Ne.symm (opp col4 col9)), n9_11, (Ne.symm (opp rfl col9))⟩, ⟨(opp col2 col10), n2_3, (opp col2 col14), n2_6, (opp col2 col13), n2_5, (opp col2 col16), n2_7, (opp col2 col15), n2_4, (opp col2 col11), (Ne.symm n0_2)⟩, ⟨(Ne.symm (opp col3 col10)), n10_14, (Ne.symm (opp col6 col10)), n10_13, (Ne.symm (opp col5 col10)), n10_16, (Ne.symm (opp col7 col10)), n10_15, (Ne.symm (opp col4 col10)), n10_11, (Ne.symm (opp rfl col10))⟩, ⟨(opp col3 col14), n3_6, (opp col3 col13), n3_5, (opp col3 col16), n3_7, (opp col3 col15), n3_4, (opp col3 col11), (Ne.symm n0_3)⟩, ⟨(Ne.symm (opp col6 col14)), (Ne.symm n13_14), (Ne.symm (opp col5 col14)), n14_16, (Ne.symm (opp col7 col14)), n14_15, (Ne.symm (opp col4 col14)), (Ne.symm n11_14), (Ne.symm (opp rfl col14))⟩, ⟨(opp col6 col13), (Ne.symm n5_6), (opp col6 col16), n6_7, (opp col6 col15), (Ne.symm n4_6), (opp col6 col11), (Ne.symm n0_6)⟩, ⟨(Ne.symm (opp col5 col13)), n13_16, (Ne.symm (opp col7 col13)), n13_15, (Ne.symm (opp col4 col13)), (Ne.symm n11_13), (Ne.symm (opp rfl col13))⟩, ⟨(opp col5 col16), n5_7, (opp col5 col15), (Ne.symm n4_5), (opp col5 col11), (Ne.symm n0_5)⟩, ⟨(Ne.symm (opp col7 col16)), (Ne.symm n15_16), (Ne.symm (opp col4 col16)), (Ne.symm n11_16), (Ne.symm (opp rfl col16))⟩, ⟨(opp col7 col15), (Ne.symm n4_7), (opp col7 col11), (Ne.symm n0_7)⟩, ⟨(Ne.symm (opp col4 col15)), (Ne.symm n11_15), (Ne.symm (opp rfl col15))⟩, ⟨(opp col4 col11), (Ne.symm n0_4)⟩, (Ne.symm (opp rfl col11))⟩

#print axioms immersion_has_cycle
end Erdos64.FourHex
