/- Adapted from RA fangtang, TheoremC/Assembly.lean build_piece,
   eg-large-girth-v1.0, commit 96e26f1f10ba1de172888af933c39a299ab52c5a.
   Replace girth-based local tree with five supplied physical stems. -/
import VivianGeneralAssembly
import VivianCleanSupply
namespace Erdos64VivianAssembly
open SimpleGraph TheoremC Erdos64Vivian
open scoped Classical
variable {V : Type*} [DecidableEq V] [Fintype V]

structure StemCenters (G : SimpleGraph V) (R : Finset V) where
  a : V
  b : V
  c : V
  haR : a∈R
  hbR : b∈R
  hcR : c∈R
  hab : a≠b
  hbc : b≠c
  hac : a≠c
  hadj_ab : G.Adj a b
  hadj_bc : G.Adj b c
  centerOf : Fin 5→V
  centerOf_0 : centerOf 0=a
  centerOf_1 : centerOf 1=a
  centerOf_2 : centerOf 2=b
  centerOf_3 : centerOf 3=c
  centerOf_4 : centerOf 4=c

theorem piece_from_five_stems (G : SimpleGraph V) {W X R : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    (hX_room : (X.card:ℝ)+(3*(D W.card:ℝ)+100)≤(L W.card:ℝ)^40)
    (hBudget : 5*augmentationBudget W.card + 4*H W.card + 2*(H W.card+1)+20≤D W.card)
    (tgt : Fin 5 → Fin (tRes W.card)) (htgt_inj : Function.Injective tgt)
    (LT : StemCenters G R) (hR_sub : R⊆W \ (RS.allVerts∪X))
    (perm : Equiv.Perm (Fin 5)) (tPt : Fin 5→V)
    (stem : ∀i : Fin 5,(subG G W).Walk (LT.centerOf i) (tPt i))
    (htPt : ∀i,tPt i∈(RS.res (tgt (perm i))).verts)
    (hp : ∀i,(stem i).IsPath)
    (hi : ∀i w,w∈(stem i).support→w≠tPt i→w∉X∧w∉RS.allVerts)
    (hstem_disj : ∀ (i j : Fin 5), i ≠ j → ∀ w ∈ (stem i).support, w ∈ (stem j).support →
      w = LT.centerOf i ∧ w = LT.centerOf j)
    (hstem_sum : (∑ i : Fin 5,(stem i).length) ≤ 5*augmentationBudget W.card) :
    ∃ P : Piece G W RS, Disjoint P.thinVerts X ∧
      (∀ i : Fin 5, ∃ j : Fin 5, P.resIdx i=tgt j) := by
  let resIdx : Fin 5→Fin (tRes W.card) := fun i=>tgt (perm i)
  have hresIdx_inj : Function.Injective resIdx := htgt_inj.comp perm.injective
  have hR_subW : R⊆W := hR_sub.trans Finset.sdiff_subset
  have hR_disj_all : Disjoint R (RS.allVerts∪X) :=
    Disjoint.mono_left hR_sub disjoint_sdiff_self_left
  have hstem : ∀i,(stem i).IsPath ∧ True ∧
      (∀w∈(stem i).support,w≠tPt i→w∉X∧w∉RS.allVerts) ∧ True :=
    fun i=>⟨hp i,trivial,hi i,trivial⟩
  -- Connect `resIdx 0` and `resIdx 3` avoiding `X` and all 5 stems outside `RS.allVerts`!
  let stemThin : Finset V :=
    (Finset.univ.biUnion (fun i : Fin 5 => (stem i).support.toFinset)) \ RS.allVerts
  let Xconn : Finset V := X ∪ stemThin
  have hstemThin_le : stemThin.card ≤ D W.card + 5 := by
    have h1 : stemThin.card ≤ ∑ i : Fin 5, ((stem i).length + 1) := by
      calc stemThin.card ≤ (Finset.univ.biUnion (fun i : Fin 5 => (stem i).support.toFinset)).card :=
            Finset.card_le_card Finset.sdiff_subset
        _ ≤ ∑ i : Fin 5, (stem i).support.toFinset.card := Finset.card_biUnion_le
        _ ≤ ∑ i : Fin 5, ((stem i).length + 1) :=
            Finset.sum_le_sum (fun i _ => walk_support_toFinset_card_le _)
    have h2 : ∑ i : Fin 5, ((stem i).length + 1) = (∑ i : Fin 5, (stem i).length) + 5 := by
      rw [Finset.sum_add_distrib]; simp
    have hD := hBudget
    omega
  have hXconn_le : (Xconn.card : ℝ) ≤ (L W.card : ℝ) ^ 40 := by
    have h1 : Xconn.card ≤ X.card + (D W.card + 5) :=
      le_trans (Finset.card_union_le _ _) (Nat.add_le_add_left hstemThin_le _)
    have h1R : (Xconn.card : ℝ) ≤ (X.card : ℝ) + ((D W.card : ℝ) + 5) := by exact_mod_cast h1
    have hDnn : (0 : ℝ) ≤ (D W.card : ℝ) := by positivity
    linarith only [h1R, hX_room, hDnn]
  have h03_ne : resIdx 0 ≠ resIdx 3 := fun h => by
    have := hresIdx_inj h; cases this
  obtain ⟨u₀, hu₀, u₃, hu₃, conn, hconn_path, hconn_ge1, hconn_le, hconn_int⟩ :=
    connection_rule G hW hOk RS h03_ne hXconn_le
  obtain ⟨tp0, htp0_path, htp0_le, _⟩ := (RS.res (resIdx 0)).treePath (tPt 0) (htPt 0) u₀ hu₀
  obtain ⟨tp3, htp3_path, htp3_le, _⟩ := (RS.res (resIdx 3)).treePath u₃ hu₃ (tPt 3) (htPt 3)
  let tp0W : (subG G W).Walk (tPt 0) u₀ := tp0.mapLe (subG_mono G (RS.res (resIdx 0)).verts_sub_W)
  let tp3W : (subG G W).Walk u₃ (tPt 3) := tp3.mapLe (subG_mono G (RS.res (resIdx 3)).verts_sub_W)
  have htp0W_sub : ∀ z ∈ tp0W.support, z ∈ (RS.res (resIdx 0)).verts := by
    intro z hz; rw [walk_support_mapLe] at hz
    exact walk_support_subset_of_subG tp0 (htPt 0) z hz
  have htp3W_sub : ∀ z ∈ tp3W.support, z ∈ (RS.res (resIdx 3)).verts := by
    intro z hz; rw [walk_support_mapLe] at hz
    exact walk_support_subset_of_subG tp3 hu₃ z hz
  -- Build the long `a → c` arc `arcAC : Walk LT.a LT.c`:
  let s0W : (subG G W).Walk LT.a (tPt 0) := (stem 0).copy LT.centerOf_0 rfl
  let s3W : (subG G W).Walk LT.c (tPt 3) := (stem 3).copy LT.centerOf_3 rfl
  let bridge : (subG G W).Walk (tPt 0) (tPt 3) := (tp0W.append conn).append tp3W
  have htp0_conn : (tp0W.append conn).IsPath := by
    apply isPath_append_of_disj (htp0_path.mapLe _) hconn_path
    intro z h1 h2
    by_contra hzu
    have hz0 : z ∈ (RS.res (resIdx 0)).verts := htp0W_sub z h1
    have hzu3 : z ≠ u₃ := fun h =>
      Finset.disjoint_left.mp (RS.disjoint _ _ h03_ne) hz0 (h ▸ hu₃)
    exact (hconn_int z h2 hzu hzu3).2 (Finset.mem_biUnion.mpr ⟨resIdx 0, Finset.mem_univ _, hz0⟩)
  have hbridge_path : bridge.IsPath := by
    apply isPath_append_of_disj htp0_conn (htp3_path.mapLe _)
    intro z h1 h2
    by_contra hzu3
    have hz3 : z ∈ (RS.res (resIdx 3)).verts := htp3W_sub z h2
    rcases walk_support_append_mem _ _ h1 with htp | hc
    · exact Finset.disjoint_left.mp (RS.disjoint _ _ h03_ne) (htp0W_sub z htp) hz3
    · have hzu0 : z ≠ u₀ := fun h =>
        Finset.disjoint_left.mp (RS.disjoint _ _ h03_ne) (h ▸ hu₀) hz3
      exact (hconn_int z hc hzu0 hzu3).2 (Finset.mem_biUnion.mpr ⟨resIdx 3, Finset.mem_univ _, hz3⟩)
  -- Helper: vertices of `bridge` outside `res(0) ∪ res(3)` are strictly internal to `conn`,
  -- hence outside `Xconn` (so outside `X` and all 5 stems) and outside `RS.allVerts`!
  have hbridge_verts : ∀ z ∈ bridge.support,
      z ∈ (RS.res (resIdx 0)).verts ∨ z ∈ (RS.res (resIdx 3)).verts ∨
      (z ∈ conn.support ∧ z ≠ u₀ ∧ z ≠ u₃ ∧ z ∉ Xconn ∧ z ∉ RS.allVerts) := by
    intro z hz
    rcases walk_support_append_mem _ _ hz with h1 | h3
    · rcases walk_support_append_mem _ _ h1 with h0 | hc
      · exact Or.inl (htp0W_sub z h0)
      · by_cases hzu0 : z = u₀
        · exact Or.inl (hzu0 ▸ hu₀)
        · by_cases hzu3 : z = u₃
          · exact Or.inr (Or.inl (hzu3 ▸ hu₃))
          · rcases hconn_int z hc hzu0 hzu3 with ⟨hnx, hnr⟩
            exact Or.inr (Or.inr ⟨hc, hzu0, hzu3, hnx, hnr⟩)
    · exact Or.inr (Or.inl (htp3W_sub z h3))
  -- Any stem `i` only meets `bridge` at `tPt 0` (when `i = 0`) or `tPt 3` (when `i = 3`)!
  have hstem_bridge_disj : ∀ (i : Fin 5) (z : V), z ∈ (stem i).support → z ∈ bridge.support →
      (i = 0 ∧ z = tPt 0) ∨ (i = 3 ∧ z = tPt 3) := by
    intro i z hzs hzb
    rcases hbridge_verts z hzb with hz0 | hz3 | ⟨_, _, _, hnx, hnr⟩
    · have hzt : z = tPt i := by
        by_contra hne
        exact ((hstem i).2.2.1 z hzs hne).2 (Finset.mem_biUnion.mpr ⟨resIdx 0, Finset.mem_univ _, hz0⟩)
      subst hzt
      have hi0 : i = 0 := by
        by_contra hne
        exact Finset.disjoint_left.mp (RS.disjoint (resIdx i) (resIdx 0)
          (fun h => hne (hresIdx_inj h))) (htPt i) hz0
      subst hi0; exact Or.inl ⟨rfl, rfl⟩
    · have hzt : z = tPt i := by
        by_contra hne
        exact ((hstem i).2.2.1 z hzs hne).2 (Finset.mem_biUnion.mpr ⟨resIdx 3, Finset.mem_univ _, hz3⟩)
      subst hzt
      have hi3 : i = 3 := by
        by_contra hne
        exact Finset.disjoint_left.mp (RS.disjoint (resIdx i) (resIdx 3)
          (fun h => hne (hresIdx_inj h))) (htPt i) hz3
      subst hi3; exact Or.inr ⟨rfl, rfl⟩
    · exfalso
      by_cases hzt : z = tPt i
      · subst hzt
        exact hnr (Finset.mem_biUnion.mpr ⟨resIdx i, Finset.mem_univ _, htPt i⟩)
      · have hmem_st : z ∈ stemThin :=
          Finset.mem_sdiff.mpr ⟨Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ _, List.mem_toFinset.mpr hzs⟩,
            ((hstem i).2.2.1 z hzs hzt).2⟩
        exact hnx (Finset.mem_union_right _ hmem_st)
  let s0_bridge : (subG G W).Walk LT.a (tPt 3) := s0W.append bridge
  have hs0_bridge_path : s0_bridge.IsPath := by
    apply isPath_append_of_disj ((SimpleGraph.Walk.isPath_copy _ _ _).mpr (hstem 0).1) hbridge_path
    intro z h1 h2
    rw [SimpleGraph.Walk.support_copy] at h1
    rcases hstem_bridge_disj 0 z h1 h2 with ⟨_, rfl⟩ | ⟨h03, _⟩
    · rfl
    · cases h03
  let arcAC : (subG G W).Walk LT.a LT.c := s0_bridge.append s3W.reverse
  have harcAC_path : arcAC.IsPath := by
    apply isPath_append_of_disj hs0_bridge_path ((SimpleGraph.Walk.isPath_copy _ _ _).mpr (hstem 3).1).reverse
    intro z h1 h2
    rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h2
    rcases walk_support_append_mem _ _ h1 with hs0 | hbr
    · rw [SimpleGraph.Walk.support_copy] at hs0
      rcases hstem_disj 0 3 (by decide) z hs0 h2 with ⟨hza, hzc⟩
      rw [LT.centerOf_0] at hza; rw [LT.centerOf_3] at hzc
      exact absurd (hza.symm.trans hzc) LT.hac
    · rcases hstem_bridge_disj 3 z h2 hbr with ⟨h30, _⟩ | ⟨_, rfl⟩
      · cases h30
      · rfl
  -- Check `LT.b ∉ arcAC.support`!
  have hb_not_arcAC : LT.b ∉ arcAC.support := by
    intro hb_in
    rcases walk_support_append_mem _ _ hb_in with h1 | hs3
    · rcases walk_support_append_mem _ _ h1 with hs0 | hbr
      · rw [SimpleGraph.Walk.support_copy] at hs0
        have hb_st2 : LT.b ∈ (stem 2).support := by
          rw [← LT.centerOf_2]; exact SimpleGraph.Walk.start_mem_support _
        rcases hstem_disj 0 2 (by decide) LT.b hs0 hb_st2 with ⟨hba, _⟩
        rw [LT.centerOf_0] at hba; exact LT.hab hba.symm
      · have hb_st2 : LT.b ∈ (stem 2).support := by
          rw [← LT.centerOf_2]; exact SimpleGraph.Walk.start_mem_support _
        rcases hstem_bridge_disj 2 LT.b hb_st2 hbr with ⟨h, _⟩ | ⟨h, _⟩ <;> cases h
    · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at hs3
      have hb_st2 : LT.b ∈ (stem 2).support := by
        rw [← LT.centerOf_2]; exact SimpleGraph.Walk.start_mem_support _
      rcases hstem_disj 3 2 (by decide) LT.b hs3 hb_st2 with ⟨hbc, _⟩
      rw [LT.centerOf_3] at hbc; exact LT.hbc hbc
  -- Close `arcAC` via `c - b - a` to get a simple cycle of length `arcAC.length + 2`, proving `487 ≤ cycLen`!
  have habW : (subG G W).Adj LT.a LT.b := ⟨hR_subW LT.haR, hR_subW LT.hbR, LT.hadj_ab⟩
  have hbcW : (subG G W).Adj LT.b LT.c := ⟨hR_subW LT.hbR, hR_subW LT.hcR, LT.hadj_bc⟩
  let pathCBA : (subG G W).Walk LT.c LT.a := .cons hbcW.symm (.cons habW.symm .nil)
  have hCBA_path : pathCBA.IsPath := by
    apply SimpleGraph.Walk.IsPath.mk'
    simp [pathCBA, LT.hbc.symm, LT.hac.symm, LT.hab.symm]
  have hcyc : (arcAC.append pathCBA).IsCycle := by
    apply isCycle_append_of_disj harcAC_path hCBA_path
    · have h1 : 1 ≤ arcAC.length := by
        by_contra h0
        exact LT.hac (SimpleGraph.Walk.eq_of_length_eq_zero (p := arcAC) (by omega))
      simp only [pathCBA, SimpleGraph.Walk.length_cons, SimpleGraph.Walk.length_nil]
      omega
    · intro z hz1 hz2
      simp only [pathCBA, SimpleGraph.Walk.support_cons, SimpleGraph.Walk.support_nil,
        List.mem_cons, List.not_mem_nil, or_false] at hz2
      rcases hz2 with rfl | rfl | rfl
      · exact Or.inr rfl
      · exact absurd hz1 hb_not_arcAC
      · exact Or.inl rfl
  let cycLen := arcAC.length + 2
  have hcycLen_ge : 3 ≤ cycLen := by
    have := hcyc.three_le_length
    simpa [cycLen, pathCBA, SimpleGraph.Walk.length_append] using this
  -- Length sum bound `stemA + stemB + stemC + cycLen ≤ D W.card`:
  have hstem_sum_le : (stem 1).length + (stem 2).length + (stem 4).length + cycLen ≤ D W.card := by
    have harc_len : arcAC.length = (stem 0).length + tp0.length + conn.length + tp3.length + (stem 3).length := by
      simp only [arcAC, s0_bridge, bridge, s0W, s3W, tp0W, tp3W, SimpleGraph.Walk.length_append,
        SimpleGraph.Walk.length_reverse, SimpleGraph.Walk.length_copy, walk_length_mapLe]
      omega
    have hsum5 : ∑ i : Fin 5, (stem i).length =
        (stem 0).length + (stem 1).length + (stem 2).length + (stem 3).length + (stem 4).length := by
      simp [Fin.sum_univ_five]
    have hD := hBudget
    omega
  -- Define `thinVerts` = `(stemThin ∪ conn.support.toFinset) \ RS.allVerts`!
  let thinVerts : Finset V := stemThin ∪ (conn.support.toFinset \ RS.allVerts)
  have hthin_disj_res : Disjoint thinVerts RS.allVerts :=
    Finset.disjoint_union_left.mpr ⟨disjoint_sdiff_self_left, disjoint_sdiff_self_left⟩
  have hthin_disj_X : Disjoint thinVerts X := by
    rw [Finset.disjoint_left]
    intro z hzt hzX
    rcases Finset.mem_union.mp hzt with hst | hcn
    · rcases Finset.mem_sdiff.mp hst with ⟨hbi, hnr⟩
      rcases Finset.mem_biUnion.mp hbi with ⟨i, _, hzi⟩
      have hztp : z ≠ tPt i := fun h =>
        hnr (Finset.mem_biUnion.mpr ⟨resIdx i, Finset.mem_univ _, h ▸ htPt i⟩)
      exact ((hstem i).2.2.1 z (List.mem_toFinset.mp hzi) hztp).1 hzX
    · rcases Finset.mem_sdiff.mp hcn with ⟨hzc, hnr⟩
      have hzu0 : z ≠ u₀ := fun h => hnr (Finset.mem_biUnion.mpr ⟨resIdx 0, Finset.mem_univ _, h ▸ hu₀⟩)
      have hzu3 : z ≠ u₃ := fun h => hnr (Finset.mem_biUnion.mpr ⟨resIdx 3, Finset.mem_univ _, h ▸ hu₃⟩)
      exact (hconn_int z (List.mem_toFinset.mp hzc) hzu0 hzu3).1 (Finset.mem_union_left _ hzX)
  have hthin_sub_W : thinVerts ⊆ W := by
    intro z hz
    rcases Finset.mem_union.mp hz with hst | hcn
    · rcases Finset.mem_biUnion.mp (Finset.mem_sdiff.mp hst).1 with ⟨i, _, hzi⟩
      have hctrW : LT.centerOf i ∈ W := hR_subW (by
        fin_cases i
        · change LT.centerOf 0 ∈ R; rw [LT.centerOf_0]; exact LT.haR
        · change LT.centerOf 1 ∈ R; rw [LT.centerOf_1]; exact LT.haR
        · change LT.centerOf 2 ∈ R; rw [LT.centerOf_2]; exact LT.hbR
        · change LT.centerOf 3 ∈ R; rw [LT.centerOf_3]; exact LT.hcR
        · change LT.centerOf 4 ∈ R; rw [LT.centerOf_4]; exact LT.hcR)
      exact walk_support_subset_of_subG (stem i) hctrW z (List.mem_toFinset.mp hzi)
    · exact walk_support_subset_of_subG conn ((RS.res (resIdx 0)).verts_sub_W hu₀) z
        (List.mem_toFinset.mp (Finset.mem_sdiff.mp hcn).1)
  have hthin_card : thinVerts.card ≤ 3 * D W.card + 100 := by
    have h1 : thinVerts.card ≤ stemThin.card + (conn.support.toFinset \ RS.allVerts).card :=
      Finset.card_union_le stemThin (conn.support.toFinset \ RS.allVerts)
    have h2 : (conn.support.toFinset \ RS.allVerts).card ≤ conn.length + 1 :=
      le_trans (Finset.card_le_card Finset.sdiff_subset) (walk_support_toFinset_card_le conn)
    have hD := hBudget
    omega
  -- Helper: any vertex of `arcAC` lies in `thinVerts ∪ res(0) ∪ res(3)`!
  have harcAC_verts : ∀ z ∈ arcAC.support,
      z ∈ thinVerts ∪ (RS.res (resIdx 0)).verts ∪ (RS.res (resIdx 3)).verts := by
    intro z hz
    rcases walk_support_append_mem _ _ hz with h1 | hs3
    · rcases walk_support_append_mem _ _ h1 with hs0 | hbr
      · rw [SimpleGraph.Walk.support_copy] at hs0
        by_cases hzt : z = tPt 0
        · exact Finset.mem_union_left _ (Finset.mem_union_right _ (hzt ▸ htPt 0))
        · have hnr := ((hstem 0).2.2.1 z hs0 hzt).2
          exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _
            (Finset.mem_sdiff.mpr ⟨Finset.mem_biUnion.mpr ⟨0, Finset.mem_univ _, List.mem_toFinset.mpr hs0⟩, hnr⟩)))
      · rcases hbridge_verts z hbr with hz0 | hz3 | ⟨hzc, _, _, _, hnr⟩
        · exact Finset.mem_union_left _ (Finset.mem_union_right _ hz0)
        · exact Finset.mem_union_right _ hz3
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _
            (Finset.mem_sdiff.mpr ⟨List.mem_toFinset.mpr hzc, hnr⟩)))
    · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at hs3
      by_cases hzt : z = tPt 3
      · exact Finset.mem_union_right _ (hzt ▸ htPt 3)
      · have hnr := ((hstem 3).2.2.1 z hs3 hzt).2
        exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _
          (Finset.mem_sdiff.mpr ⟨Finset.mem_biUnion.mpr ⟨3, Finset.mem_univ _, List.mem_toFinset.mpr hs3⟩, hnr⟩)))
  -- Helper: any vertex of `stem i` (`i ∈ {1, 2, 4}`) other than `tPt i` lies in `thinVerts`!
  have hstem_in_thin : ∀ (i : Fin 5) (z : V), z ∈ (stem i).support → z ≠ tPt i → z ∈ thinVerts := by
    intro i z hzs hzt
    exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr
      ⟨Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ _, List.mem_toFinset.mpr hzs⟩,
        ((hstem i).2.2.1 z hzs hzt).2⟩)
  -- Helper: `stem 1`, `stem 2`, `stem 4` only touch `arcAC` at `LT.a` (for `stem 1`), nowhere (for `stem 2`), `LT.c` (for `stem 4`)!
  have hs1_arc : ∀ z ∈ (stem 1).support, z ∈ arcAC.support → z = LT.a := by
    intro z h1 h2
    rcases walk_support_append_mem _ _ h2 with h2a | hs3
    · rcases walk_support_append_mem _ _ h2a with hs0 | hbr
      · rw [SimpleGraph.Walk.support_copy] at hs0
        exact (hstem_disj 1 0 (by decide) z h1 hs0).1.trans LT.centerOf_1
      · rcases hstem_bridge_disj 1 z h1 hbr with ⟨h, _⟩ | ⟨h, _⟩ <;> cases h
    · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at hs3
      rcases hstem_disj 1 3 (by decide) z h1 hs3 with ⟨hza, hzc⟩
      rw [LT.centerOf_1] at hza; rw [LT.centerOf_3] at hzc
      exact absurd (hza.symm.trans hzc) LT.hac
  have hs2_arc : ∀ z ∈ (stem 2).support, z ∉ arcAC.support := by
    intro z h1 h2
    rcases walk_support_append_mem _ _ h2 with h2a | hs3
    · rcases walk_support_append_mem _ _ h2a with hs0 | hbr
      · rw [SimpleGraph.Walk.support_copy] at hs0
        rcases hstem_disj 2 0 (by decide) z h1 hs0 with ⟨hzb, hza⟩
        rw [LT.centerOf_2] at hzb; rw [LT.centerOf_0] at hza
        exact LT.hab (hza.symm.trans hzb)
      · rcases hstem_bridge_disj 2 z h1 hbr with ⟨h, _⟩ | ⟨h, _⟩ <;> cases h
    · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at hs3
      rcases hstem_disj 2 3 (by decide) z h1 hs3 with ⟨hzb, hzc⟩
      rw [LT.centerOf_2] at hzb; rw [LT.centerOf_3] at hzc
      exact LT.hbc (hzb.symm.trans hzc)
  have hs4_arc : ∀ z ∈ (stem 4).support, z ∈ arcAC.support → z = LT.c := by
    intro z h1 h2
    rcases walk_support_append_mem _ _ h2 with h2a | hs3
    · rcases walk_support_append_mem _ _ h2a with hs0 | hbr
      · rw [SimpleGraph.Walk.support_copy] at hs0
        rcases hstem_disj 4 0 (by decide) z h1 hs0 with ⟨hzc, hza⟩
        rw [LT.centerOf_4] at hzc; rw [LT.centerOf_0] at hza
        exact absurd (hza.symm.trans hzc) LT.hac
      · rcases hstem_bridge_disj 4 z h1 hbr with ⟨h, _⟩ | ⟨h, _⟩ <;> cases h
    · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at hs3
      exact (hstem_disj 4 3 (by decide) z h1 hs3).1.trans LT.centerOf_4
  -- Assemble the 4 simple paths `acLong`, `acShort`, `bcShort`, `bcLong`!
  let s1W : (subG G W).Walk LT.a (tPt 1) := (stem 1).copy LT.centerOf_1 rfl
  let s2W : (subG G W).Walk LT.b (tPt 2) := (stem 2).copy LT.centerOf_2 rfl
  let s4W : (subG G W).Walk LT.c (tPt 4) := (stem 4).copy LT.centerOf_4 rfl
  have hs1p : s1W.IsPath := (SimpleGraph.Walk.isPath_copy _ _ _).mpr (hstem 1).1
  have hs2p : s2W.IsPath := (SimpleGraph.Walk.isPath_copy _ _ _).mpr (hstem 2).1
  have hs4p : s4W.IsPath := (SimpleGraph.Walk.isPath_copy _ _ _).mpr (hstem 4).1
  have harc_s4_path : (arcAC.append s4W).IsPath := by
    apply isPath_append_of_disj harcAC_path hs4p
    intro z h1 h2; rw [SimpleGraph.Walk.support_copy] at h2; exact hs4_arc z h2 h1
  let acLong : (subG G W).Walk (tPt 1) (tPt 4) := s1W.reverse.append (arcAC.append s4W)
  have hacLong_path : acLong.IsPath := by
    apply isPath_append_of_disj hs1p.reverse harc_s4_path
    intro z h1 h2
    rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h1
    rcases walk_support_append_mem _ _ h2 with h2a | h2b
    · exact hs1_arc z h1 h2a
    · rw [SimpleGraph.Walk.support_copy] at h2b
      rcases hstem_disj 1 4 (by decide) z h1 h2b with ⟨hza, hzc⟩
      rw [LT.centerOf_1] at hza; rw [LT.centerOf_4] at hzc
      exact absurd (hza.symm.trans hzc) LT.hac
  have hb_not_s4 : LT.b ∉ s4W.support := by
    intro h; rw [SimpleGraph.Walk.support_copy] at h
    have hb2 : LT.b ∈ (stem 2).support := by rw [← LT.centerOf_2]; exact SimpleGraph.Walk.start_mem_support _
    rcases hstem_disj 2 4 (by decide) LT.b hb2 h with ⟨_, hbc⟩
    rw [LT.centerOf_4] at hbc; exact LT.hbc hbc
  have ha_not_s4 : LT.a ∉ s4W.support := by
    intro h; rw [SimpleGraph.Walk.support_copy] at h
    have ha1 : LT.a ∈ (stem 1).support := by rw [← LT.centerOf_1]; exact SimpleGraph.Walk.start_mem_support _
    rcases hstem_disj 1 4 (by decide) LT.a ha1 h with ⟨_, hac⟩
    rw [LT.centerOf_4] at hac; exact LT.hac hac
  let pathAB_s4 : (subG G W).Walk LT.a (tPt 4) := .cons habW (.cons hbcW s4W)
  have hpathAB_s4_path : pathAB_s4.IsPath :=
    SimpleGraph.Walk.IsPath.cons (SimpleGraph.Walk.IsPath.cons hs4p hb_not_s4) (by
      simp only [SimpleGraph.Walk.support_cons, List.mem_cons, not_or]; exact ⟨LT.hab, ha_not_s4⟩)
  let acShort : (subG G W).Walk (tPt 1) (tPt 4) := s1W.reverse.append pathAB_s4
  have hacShort_path : acShort.IsPath := by
    apply isPath_append_of_disj hs1p.reverse hpathAB_s4_path
    intro z h1 h2
    rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h1
    simp only [pathAB_s4, SimpleGraph.Walk.support_cons, List.mem_cons] at h2
    rcases h2 with rfl | rfl | hs4
    · rfl
    · have hb2 : LT.b ∈ (stem 2).support := by rw [← LT.centerOf_2]; exact SimpleGraph.Walk.start_mem_support _
      rcases hstem_disj 1 2 (by decide) LT.b h1 hb2 with ⟨hba, _⟩
      rw [LT.centerOf_1] at hba; exact absurd hba.symm LT.hab
    · rw [SimpleGraph.Walk.support_copy] at hs4
      rcases hstem_disj 1 4 (by decide) z h1 hs4 with ⟨hza, hzc⟩
      rw [LT.centerOf_1] at hza; rw [LT.centerOf_4] at hzc
      exact absurd (hza.symm.trans hzc) LT.hac
  let bcShort : (subG G W).Walk (tPt 2) (tPt 4) := s2W.reverse.append (.cons hbcW s4W)
  have hbcShort_path : bcShort.IsPath := by
    apply isPath_append_of_disj hs2p.reverse (SimpleGraph.Walk.IsPath.cons hs4p hb_not_s4)
    intro z h1 h2
    rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h1
    simp only [SimpleGraph.Walk.support_cons, List.mem_cons] at h2
    rcases h2 with rfl | hs4
    · rfl
    · rw [SimpleGraph.Walk.support_copy] at hs4
      rcases hstem_disj 2 4 (by decide) z h1 hs4 with ⟨hzb, hzc⟩
      rw [LT.centerOf_2] at hzb; rw [LT.centerOf_4] at hzc
      exact absurd (hzb.symm.trans hzc) LT.hbc
  let bcLong : (subG G W).Walk (tPt 2) (tPt 4) := s2W.reverse.append (.cons habW.symm (arcAC.append s4W))
  have hbcLong_path : bcLong.IsPath := by
    have hnot : LT.b ∉ (arcAC.append s4W).support := by
      intro hm; rcases walk_support_append_mem _ _ hm with h1 | h2
      · exact hb_not_arcAC h1
      · exact hb_not_s4 h2
    apply isPath_append_of_disj hs2p.reverse (SimpleGraph.Walk.IsPath.cons harc_s4_path hnot)
    intro z h1 h2
    rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h1
    simp only [SimpleGraph.Walk.support_cons, List.mem_cons] at h2
    rcases h2 with rfl | h2'
    · rfl
    · rcases walk_support_append_mem _ _ h2' with h2a | h2b
      · exact absurd h2a (hs2_arc z h1)
      · rw [SimpleGraph.Walk.support_copy] at h2b
        rcases hstem_disj 2 4 (by decide) z h1 h2b with ⟨hzb, hzc⟩
        rw [LT.centerOf_2] at hzb; rw [LT.centerOf_4] at hzc
        exact absurd (hzb.symm.trans hzc) LT.hbc
  have ha_thin : LT.a ∈ thinVerts := by
    have ha0 : LT.a ∈ (stem 0).support := by rw [← LT.centerOf_0]; exact SimpleGraph.Walk.start_mem_support _
    have hat : LT.a ≠ tPt 0 := fun h =>
      Finset.disjoint_left.mp hR_disj_all LT.haR (Finset.mem_union_left _
        (Finset.mem_biUnion.mpr ⟨resIdx 0, Finset.mem_univ _, h ▸ htPt 0⟩))
    exact hstem_in_thin 0 LT.a ha0 hat
  have hb_thin : LT.b ∈ thinVerts := by
    have hb2 : LT.b ∈ (stem 2).support := by rw [← LT.centerOf_2]; exact SimpleGraph.Walk.start_mem_support _
    have hbt : LT.b ≠ tPt 2 := fun h =>
      Finset.disjoint_left.mp hR_disj_all LT.hbR (Finset.mem_union_left _
        (Finset.mem_biUnion.mpr ⟨resIdx 2, Finset.mem_univ _, h ▸ htPt 2⟩))
    exact hstem_in_thin 2 LT.b hb2 hbt
  refine ⟨{
    resIdx := resIdx
    resIdx_inj := hresIdx_inj
    thinVerts := thinVerts
    thinVerts_sub_W := hthin_sub_W
    thinVerts_disj_res := hthin_disj_res
    thinVerts_card := hthin_card
    cycLen := cycLen
    cycLen_ge := hcycLen_ge
    cycLen_le := by omega
    ptA := tPt 1
    ptB := tPt 2
    ptC := tPt 4
    hptA := htPt 1
    hptB := htPt 2
    hptC := htPt 4
    stemA := (stem 1).length
    stemB := (stem 2).length
    stemC := (stem 4).length
    stem_sum_le := hstem_sum_le
    acLong := acLong
    acShort := acShort
    acLong_path := hacLong_path
    acShort_path := hacShort_path
    acLong_len := by
      simp only [acLong, s1W, s4W, cycLen, SimpleGraph.Walk.length_append,
        SimpleGraph.Walk.length_reverse, SimpleGraph.Walk.length_copy]; omega
    acShort_len := by
      simp only [acShort, pathAB_s4, s1W, s4W, SimpleGraph.Walk.length_append,
        SimpleGraph.Walk.length_reverse, SimpleGraph.Walk.length_cons,
        SimpleGraph.Walk.length_copy]; omega
    acLong_int := by
      intro w hw hwa hwc
      rcases walk_support_append_mem _ _ hw with h1 | h2
      · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h1
        exact Finset.mem_union_left _ (Finset.mem_union_left _ (hstem_in_thin 1 w h1 hwa))
      · rcases walk_support_append_mem _ _ h2 with h2a | h2b
        · exact harcAC_verts w h2a
        · rw [SimpleGraph.Walk.support_copy] at h2b
          exact Finset.mem_union_left _ (Finset.mem_union_left _ (hstem_in_thin 4 w h2b hwc))
    acShort_int := by
      intro w hw hwa hwc
      rcases walk_support_append_mem _ _ hw with h1 | h2
      · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h1
        exact Finset.mem_union_left _ (Finset.mem_union_left _ (hstem_in_thin 1 w h1 hwa))
      · simp only [pathAB_s4, SimpleGraph.Walk.support_cons, List.mem_cons] at h2
        rcases h2 with rfl | rfl | h2b
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ ha_thin)
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ hb_thin)
        · rw [SimpleGraph.Walk.support_copy] at h2b
          exact Finset.mem_union_left _ (Finset.mem_union_left _ (hstem_in_thin 4 w h2b hwc))
    bcShort := bcShort
    bcLong := bcLong
    bcShort_path := hbcShort_path
    bcLong_path := hbcLong_path
    bcShort_len := by
      simp only [bcShort, s2W, s4W, SimpleGraph.Walk.length_append,
        SimpleGraph.Walk.length_reverse, SimpleGraph.Walk.length_cons,
        SimpleGraph.Walk.length_copy]; omega
    bcLong_len := by
      simp only [bcLong, s2W, s4W, cycLen, SimpleGraph.Walk.length_append,
        SimpleGraph.Walk.length_reverse, SimpleGraph.Walk.length_cons,
        SimpleGraph.Walk.length_copy]; omega
    bcShort_int := by
      intro w hw hwb hwc
      rcases walk_support_append_mem _ _ hw with h1 | h2
      · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h1
        exact Finset.mem_union_left _ (Finset.mem_union_left _ (hstem_in_thin 2 w h1 hwb))
      · simp only [SimpleGraph.Walk.support_cons, List.mem_cons] at h2
        rcases h2 with rfl | h2b
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ hb_thin)
        · rw [SimpleGraph.Walk.support_copy] at h2b
          exact Finset.mem_union_left _ (Finset.mem_union_left _ (hstem_in_thin 4 w h2b hwc))
    bcLong_int := by
      intro w hw hwb hwc
      rcases walk_support_append_mem _ _ hw with h1 | h2
      · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse, SimpleGraph.Walk.support_copy] at h1
        exact Finset.mem_union_left _ (Finset.mem_union_left _ (hstem_in_thin 2 w h1 hwb))
      · simp only [SimpleGraph.Walk.support_cons, List.mem_cons] at h2
        rcases h2 with rfl | h2'
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ hb_thin)
        · rcases walk_support_append_mem _ _ h2' with h2a | h2b
          · exact harcAC_verts w h2a
          · rw [SimpleGraph.Walk.support_copy] at h2b
            exact Finset.mem_union_left _ (Finset.mem_union_left _ (hstem_in_thin 4 w h2b hwc))
  }, hthin_disj_X, fun i => ⟨perm i, rfl⟩⟩

#print axioms piece_from_five_stems
end Erdos64VivianAssembly
