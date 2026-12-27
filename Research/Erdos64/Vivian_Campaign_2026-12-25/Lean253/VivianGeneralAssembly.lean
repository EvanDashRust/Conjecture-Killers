/- Adapted from RA fangtang, TheoremC/Assembly.lean, eg-large-girth-v1.0, commit 96e26f1f10ba1de172888af933c39a299ab52c5a. Retains route assembly, weakens cycle lower bound to 3 and abstracts piece supply. -/
import TheoremC.Linkage
import TheoremC.WalkHelpers
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases

open SimpleGraph
open scoped Classical

namespace Erdos64VivianAssembly
open TheoremC

set_option maxRecDepth 2000

/-! ## Section 1: Walk Gluing & Cycle Construction Helpers -/

section WalkGluing

variable {V : Type*}

private lemma end_not_mem_dropLast_of_isPath {G : SimpleGraph V} {u v : V}
    {p : G.Walk u v} (hp : p.IsPath) : v ∉ p.support.dropLast := by
  induction p with
  | nil => simp [SimpleGraph.Walk.support_nil]
  | @cons a b c hab rest ih =>
      have hne : rest.support ≠ [] := SimpleGraph.Walk.support_ne_nil rest
      rw [SimpleGraph.Walk.support_cons, List.dropLast_cons_of_ne_nil hne, List.mem_cons]
      have hnd := List.nodup_cons.mp hp.support_nodup
      rintro (rfl | hm)
      · exact hnd.1 rest.end_mem_support
      · exact ih hp.of_cons hm

/-- Concatenating two simple paths sharing only their junction vertex yields a simple path. -/
lemma isPath_append_of_disj {G : SimpleGraph V} {u v w : V}
    {p : G.Walk u v} {q : G.Walk v w}
    (hp : p.IsPath) (hq : q.IsPath)
    (hdisj : ∀ z ∈ p.support, z ∈ q.support → z = v) :
    (p.append q).IsPath := by
  apply SimpleGraph.Walk.IsPath.mk'
  rw [walk_support_append_dropLast, List.nodup_append]
  refine ⟨hp.support_nodup.sublist (List.dropLast_sublist _), hq.support_nodup, ?_⟩
  intro z hzp z' hzq hzz'
  subst hzz'
  have hz_in_p : z ∈ p.support := (List.dropLast_sublist _).subset hzp
  have hzv : z = v := hdisj z hz_in_p hzq
  subst hzv
  exact end_not_mem_dropLast_of_isPath hp hzp

/-- Gluing two internally vertex-disjoint simple paths between `u` and `v` of total length `≥ 3`
    yields a simple cycle. -/
lemma isCycle_append_of_disj {G : SimpleGraph V} {u v : V}
    {p : G.Walk u v} {q : G.Walk v u}
    (hp : p.IsPath) (hq : q.IsPath)
    (hlen : 3 ≤ p.length + q.length)
    (hdisj : ∀ z ∈ p.support, z ∈ q.support → z = u ∨ z = v) :
    (p.append q).IsCycle := by
  have huv : u ≠ v := by
    rintro rfl
    cases p with
    | nil =>
        cases q with
        | nil => simp at hlen
        | cons _ r =>
            have hnd := List.nodup_cons.mp hq.support_nodup
            exact hnd.1 r.end_mem_support
    | cons _ r =>
        have hnd := List.nodup_cons.mp hp.support_nodup
        exact hnd.1 r.end_mem_support
  cases p with
  | nil => exact absurd rfl huv
  | @cons _ b _ hub rest =>
      apply isCycle_of_support_tail_nodup
      · rw [SimpleGraph.Walk.length_append]; exact hlen
      · rw [SimpleGraph.Walk.cons_append, SimpleGraph.Walk.support_cons, List.tail_cons,
          walk_support_append_dropLast, List.nodup_append]
        have hrest_path : rest.IsPath := hp.of_cons
        have hu_not_rest : u ∉ rest.support := (List.nodup_cons.mp hp.support_nodup).1
        refine ⟨hrest_path.support_nodup.sublist (List.dropLast_sublist _), hq.support_nodup, ?_⟩
        intro z hzr z' hzq hzz'
        subst hzz'
        have hz_rest : z ∈ rest.support := (List.dropLast_sublist _).subset hzr
        have hz_p : z ∈ (SimpleGraph.Walk.cons hub rest).support := List.mem_cons_of_mem _ hz_rest
        rcases hdisj z hz_p hzq with rfl | rfl
        · exact hu_not_rest hz_rest
        · exact end_not_mem_dropLast_of_isPath hrest_path hzr

lemma walk_support_toFinset_card_le [DecidableEq V] {G : SimpleGraph V} {u v : V}
    (p : G.Walk u v) : p.support.toFinset.card ≤ p.length + 1 := by
  calc p.support.toFinset.card ≤ p.support.length := List.toFinset_card_le _
    _ = p.length + 1 := SimpleGraph.Walk.length_support p

end WalkGluing

/-! ## Section 2: Adjustable Pieces (`expansion.md` §4, `girth.md` §6) -/

section Pieces

variable {V : Type*} [DecidableEq V]

/-- A constructed length-switch piece using 5 distinct reservoirs (`0, 3` on the piece cycle;
    `1, 2, 4` free at centers `a, b, c`) and `≤ 3D + 100` thin vertices outside `RS.allVerts`. -/
structure Piece (G : SimpleGraph V) (W : Finset V) (RS : ReservoirSystem G W) where
  resIdx : Fin 5 → Fin (tRes W.card)
  resIdx_inj : Function.Injective resIdx
  thinVerts : Finset V
  thinVerts_sub_W : thinVerts ⊆ W
  thinVerts_disj_res : Disjoint thinVerts RS.allVerts
  thinVerts_card : thinVerts.card ≤ 3 * D W.card + 100
  cycLen : ℕ
  cycLen_ge : 3 ≤ cycLen
  cycLen_le : cycLen ≤ D W.card
  ptA : V
  ptB : V
  ptC : V
  hptA : ptA ∈ (RS.res (resIdx 1)).verts
  hptB : ptB ∈ (RS.res (resIdx 2)).verts
  hptC : ptC ∈ (RS.res (resIdx 4)).verts
  stemA : ℕ
  stemB : ℕ
  stemC : ℕ
  stem_sum_le : stemA + stemB + stemC + cycLen ≤ D W.card
  acLong : (subG G W).Walk ptA ptC
  acShort : (subG G W).Walk ptA ptC
  acLong_path : acLong.IsPath
  acShort_path : acShort.IsPath
  acLong_len : acLong.length = stemA + (cycLen - 2) + stemC
  acShort_len : acShort.length = stemA + 2 + stemC
  acLong_int : ∀ w ∈ acLong.support, w ≠ ptA → w ≠ ptC →
    w ∈ thinVerts ∪ (RS.res (resIdx 0)).verts ∪ (RS.res (resIdx 3)).verts
  acShort_int : ∀ w ∈ acShort.support, w ≠ ptA → w ≠ ptC →
    w ∈ thinVerts ∪ (RS.res (resIdx 0)).verts ∪ (RS.res (resIdx 3)).verts
  bcShort : (subG G W).Walk ptB ptC
  bcLong : (subG G W).Walk ptB ptC
  bcShort_path : bcShort.IsPath
  bcLong_path : bcLong.IsPath
  bcShort_len : bcShort.length = stemB + 1 + stemC
  bcLong_len : bcLong.length = stemB + (cycLen - 1) + stemC
  bcShort_int : ∀ w ∈ bcShort.support, w ≠ ptB → w ≠ ptC →
    w ∈ thinVerts ∪ (RS.res (resIdx 0)).verts ∪ (RS.res (resIdx 3)).verts
  bcLong_int : ∀ w ∈ bcLong.support, w ≠ ptB → w ≠ ptC →
    w ∈ thinVerts ∪ (RS.res (resIdx 0)).verts ∪ (RS.res (resIdx 3)).verts

end Pieces

/-! ## Section 3: Route Prefixes, 3 Adjustable Routes, and Exact Even Cycles -/

section RouteAssembly

variable {V : Type*} [DecidableEq V]

/-- A partially constructed adjustable route starting at `xStart ∈ res(idxT)` and ending at
    `curPt ∈ res(curIdx)`, never touching `res(idxT)` or `res(curIdx)` internally, with all
    other internal vertices inside `usedThin ∪ usedRes`. -/
structure RoutePrefix (G : SimpleGraph V) (W : Finset V) (RS : ReservoirSystem G W)
    (idxT : Fin (tRes W.card)) where
  xStart : V
  hxStart : xStart ∈ (RS.res idxT).verts
  curIdx : Fin (tRes W.card)
  hcur_ne_T : curIdx ≠ idxT
  curPt : V
  hcurPt : curPt ∈ (RS.res curIdx).verts
  maxFlips : ℕ
  baseLen : ℕ
  usedThin : Finset V
  usedRes : Finset (Fin (tRes W.card))
  usedThin_disj_res : Disjoint usedThin RS.allVerts
  hT_not_used : idxT ∉ usedRes
  hcur_not_used : curIdx ∉ usedRes
  pathOf : ∀ k ≤ maxFlips, (subG G W).Walk xStart curPt
  pathOf_isPath : ∀ k (hk : k ≤ maxFlips), (pathOf k hk).IsPath
  pathOf_len : ∀ k (hk : k ≤ maxFlips), (pathOf k hk).length = baseLen + 2 * k
  pathOf_int : ∀ k (hk : k ≤ maxFlips),
    ∀ w ∈ (pathOf k hk).support, w ≠ xStart → w ≠ curPt →
      w ∈ usedThin ∪ usedRes.biUnion (fun i => (RS.res i).verts)

/-- Extend a `RoutePrefix` by one reservoir step from `rp.curIdx` to a fresh reservoir `nextIdx`
    via `connection_rule` avoiding `Xforb` (which covers `rp.usedThin`), adding length `∈ [1, 2D]`. -/
private lemma routePrefix_step (G : SimpleGraph V) {W Xforb : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W) {idxT : Fin (tRes W.card)}
    (rp : RoutePrefix G W RS idxT)
    (hXforb_le : (Xforb.card : ℝ) ≤ (L W.card : ℝ) ^ 40)
    (hrp_in_X : rp.usedThin ⊆ Xforb)
    (nextIdx : Fin (tRes W.card))
    (hnext_ne_cur : nextIdx ≠ rp.curIdx)
    (hnext_ne_T : nextIdx ≠ idxT)
    (hnext_not_used : nextIdx ∉ rp.usedRes) :
    ∃ (rp' : RoutePrefix G W RS idxT) (connThin : Finset V),
      rp'.curIdx = nextIdx ∧
      rp'.maxFlips = rp.maxFlips ∧
      rp.baseLen + 1 ≤ rp'.baseLen ∧
      rp'.baseLen ≤ rp.baseLen + 2 * D W.card ∧
      connThin.card ≤ 2 * (H W.card + 1) + 2 ∧
      Disjoint connThin Xforb ∧
      Disjoint connThin RS.allVerts ∧
      rp'.usedThin = rp.usedThin ∪ connThin ∧
      rp'.usedRes = insert rp.curIdx rp.usedRes := by
  obtain ⟨u, hu, v, hv, conn, hconn_path, hconn_ge1, hconn_le, hconn_int⟩ :=
    connection_rule G hW hOk RS hnext_ne_cur.symm hXforb_le
  obtain ⟨tp, htp_path, htp_le, _⟩ := (RS.res rp.curIdx).treePath rp.curPt rp.hcurPt u hu
  let tpW : (subG G W).Walk rp.curPt u := tp.mapLe (subG_mono G (RS.res rp.curIdx).verts_sub_W)
  have htpW_sub : ∀ z ∈ tpW.support, z ∈ (RS.res rp.curIdx).verts := by
    intro z hz; rw [walk_support_mapLe] at hz
    exact walk_support_subset_of_subG tp rp.hcurPt z hz
  let connThin : Finset V := conn.support.toFinset \ RS.allVerts
  have hconnThin_card : connThin.card ≤ 2 * (H W.card + 1) + 2 := by
    have h1 : connThin.card ≤ conn.support.toFinset.card := Finset.card_le_card Finset.sdiff_subset
    have h2 := walk_support_toFinset_card_le conn
    omega
  have hconnThin_disj_X : Disjoint connThin Xforb := by
    rw [Finset.disjoint_left]; intro z hz hzX
    rcases Finset.mem_sdiff.mp hz with ⟨hzc, hnr⟩
    have hzu : z ≠ u := fun h => hnr (Finset.mem_biUnion.mpr ⟨rp.curIdx, Finset.mem_univ _, h ▸ hu⟩)
    have hzv : z ≠ v := fun h => hnr (Finset.mem_biUnion.mpr ⟨nextIdx, Finset.mem_univ _, h ▸ hv⟩)
    exact (hconn_int z (List.mem_toFinset.mp hzc) hzu hzv).1 hzX
  let tail : (subG G W).Walk rp.curPt v := tpW.append conn
  have htail_path : tail.IsPath := by
    apply isPath_append_of_disj (htp_path.mapLe _) hconn_path
    intro z h1 h2
    by_contra hzu
    have hzcur := htpW_sub z h1
    have hzv : z ≠ v := fun h =>
      Finset.disjoint_left.mp (RS.disjoint _ _ hnext_ne_cur.symm) hzcur (h ▸ hv)
    exact (hconn_int z h2 hzu hzv).2 (Finset.mem_biUnion.mpr ⟨rp.curIdx, Finset.mem_univ _, hzcur⟩)
  have hpath_tail_disj : ∀ k (hk : k ≤ rp.maxFlips), ∀ z ∈ (rp.pathOf k hk).support,
      z ∈ tail.support → z = rp.curPt := by
    intro k hk z h1 h2
    by_contra hne
    have hzx : z ≠ rp.xStart := by
      rintro rfl
      rcases walk_support_append_mem _ _ h2 with ht | hc
      · exact Finset.disjoint_left.mp (RS.disjoint idxT rp.curIdx rp.hcur_ne_T.symm)
          rp.hxStart (htpW_sub _ ht)
      · have hzu : rp.xStart ≠ u := fun h =>
          Finset.disjoint_left.mp (RS.disjoint idxT rp.curIdx rp.hcur_ne_T.symm) rp.hxStart (h ▸ hu)
        have hzv : rp.xStart ≠ v := fun h =>
          Finset.disjoint_left.mp (RS.disjoint idxT nextIdx hnext_ne_T.symm) rp.hxStart (h ▸ hv)
        exact (hconn_int _ hc hzu hzv).2 (Finset.mem_biUnion.mpr ⟨idxT, Finset.mem_univ _, rp.hxStart⟩)
    have hint := rp.pathOf_int k hk z h1 hzx hne
    rcases walk_support_append_mem _ _ h2 with ht | hc
    · have hzcur := htpW_sub z ht
      rcases Finset.mem_union.mp hint with hth | hres
      · exact Finset.disjoint_left.mp rp.usedThin_disj_res hth
          (Finset.mem_biUnion.mpr ⟨rp.curIdx, Finset.mem_univ _, hzcur⟩)
      · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hzj⟩
        have hjne : j ≠ rp.curIdx := fun h => rp.hcur_not_used (h ▸ hj)
        exact Finset.disjoint_left.mp (RS.disjoint j rp.curIdx hjne) hzj hzcur
    · by_cases hzu : z = u
      · subst hzu
        rcases Finset.mem_union.mp hint with hth | hres
        · exact Finset.disjoint_left.mp rp.usedThin_disj_res hth
            (Finset.mem_biUnion.mpr ⟨rp.curIdx, Finset.mem_univ _, hu⟩)
        · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hzj⟩
          have hjne : j ≠ rp.curIdx := fun h => rp.hcur_not_used (h ▸ hj)
          exact Finset.disjoint_left.mp (RS.disjoint j rp.curIdx hjne) hzj hu
      · by_cases hzv : z = v
        · subst hzv
          rcases Finset.mem_union.mp hint with hth | hres
          · exact Finset.disjoint_left.mp rp.usedThin_disj_res hth
              (Finset.mem_biUnion.mpr ⟨nextIdx, Finset.mem_univ _, hv⟩)
          · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hzj⟩
            have hjne : j ≠ nextIdx := fun h => hnext_not_used (h ▸ hj)
            exact Finset.disjoint_left.mp (RS.disjoint j nextIdx hjne) hzj hv
        · rcases hconn_int z hc hzu hzv with ⟨hnx, hnr⟩
          rcases Finset.mem_union.mp hint with hth | hres
          · exact hnx (hrp_in_X hth)
          · rcases Finset.mem_biUnion.mp hres with ⟨j, _, hzj⟩
            exact hnr (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, hzj⟩)
  refine ⟨{
    xStart := rp.xStart
    hxStart := rp.hxStart
    curIdx := nextIdx
    hcur_ne_T := hnext_ne_T
    curPt := v
    hcurPt := hv
    maxFlips := rp.maxFlips
    baseLen := rp.baseLen + tail.length
    usedThin := rp.usedThin ∪ connThin
    usedRes := insert rp.curIdx rp.usedRes
    usedThin_disj_res := Finset.disjoint_union_left.mpr ⟨rp.usedThin_disj_res, disjoint_sdiff_self_left⟩
    hT_not_used := by
      simp only [Finset.mem_insert, not_or]; exact ⟨rp.hcur_ne_T.symm, rp.hT_not_used⟩
    hcur_not_used := by
      simp only [Finset.mem_insert, not_or]; exact ⟨hnext_ne_cur, hnext_not_used⟩
    pathOf := fun k hk => (rp.pathOf k hk).append tail
    pathOf_isPath := fun k hk => isPath_append_of_disj (rp.pathOf_isPath k hk) htail_path (hpath_tail_disj k hk)
    pathOf_len := fun k hk => by
      rw [SimpleGraph.Walk.length_append, rp.pathOf_len k hk]; omega
    pathOf_int := by
      intro k hk w hw hwx hwv
      rcases walk_support_append_mem _ _ hw with h1 | h2
      · by_cases hwc : w = rp.curPt
        · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
            ⟨rp.curIdx, Finset.mem_insert_self _ _, hwc ▸ rp.hcurPt⟩)
        · rcases Finset.mem_union.mp (rp.pathOf_int k hk w h1 hwx hwc) with hth | hres
          · exact Finset.mem_union_left _ (Finset.mem_union_left _ hth)
          · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hwj⟩
            exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
              ⟨j, Finset.mem_insert_of_mem hj, hwj⟩)
      · rcases walk_support_append_mem _ _ h2 with ht | hc
        · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
            ⟨rp.curIdx, Finset.mem_insert_self _ _, htpW_sub w ht⟩)
        · by_cases hwu : w = u
          · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
              ⟨rp.curIdx, Finset.mem_insert_self _ _, hwu ▸ hu⟩)
          · have hnr := (hconn_int w hc hwu hwv).2
            exact Finset.mem_union_left _ (Finset.mem_union_right _
              (Finset.mem_sdiff.mpr ⟨List.mem_toFinset.mpr hc, hnr⟩))
  }, connThin, rfl, rfl,
    by simp only [tail, tpW, SimpleGraph.Walk.length_append, walk_length_mapLe]; omega,
    by simp only [tail, tpW, SimpleGraph.Walk.length_append, walk_length_mapLe]
       have := hOk.step_le_2D; omega,
    hconnThin_card, hconnThin_disj_X, disjoint_sdiff_self_left, rfl, rfl⟩

/-- Extend a `RoutePrefix` by traversing a single piece `P` in either AC mode (`P.resIdx 1 → P.resIdx 4`,
    entering at `rp.curIdx = P.resIdx 1` via a tree path `rp.curPt → P.ptA`) or BC mode
    (`P.resIdx 2 → P.resIdx 4`), followed by an optional switch pair `(P₁, P₂)`!
    More cleanly: extend `rp` (currently at `rp.curIdx = P₁.resIdx 1`? Or even simpler, start from
    arbitrary `rp.curIdx` and use TWO `routePrefix_step` calls + 2 piece traversals!). -/
private lemma routePrefix_traverse_piece (G : SimpleGraph V) {W : Finset V}
    (RS : ReservoirSystem G W) {idxT : Fin (tRes W.card)}
    (rp : RoutePrefix G W RS idxT)
    (P : Piece G W RS)
    (inIdx : Fin 5) (h_in : rp.curIdx = P.resIdx inIdx)
    (h_in_ne_034 : inIdx ≠ 0 ∧ inIdx ≠ 3 ∧ inIdx ≠ 4)
    (ptIn : V) (hptIn : ptIn ∈ (RS.res (P.resIdx inIdx)).verts)
    (travBase travAlt : (subG G W).Walk ptIn P.ptC)
    (hBase_path : travBase.IsPath) (hAlt_path : travAlt.IsPath)
    (hBase_int : ∀ w ∈ travBase.support, w ≠ ptIn → w ≠ P.ptC →
      w ∈ P.thinVerts ∪ (RS.res (P.resIdx 0)).verts ∪ (RS.res (P.resIdx 3)).verts)
    (hAlt_int : ∀ w ∈ travAlt.support, w ≠ ptIn → w ≠ P.ptC →
      w ∈ P.thinVerts ∪ (RS.res (P.resIdx 0)).verts ∪ (RS.res (P.resIdx 3)).verts)
    (hP_thin_disj : Disjoint P.thinVerts rp.usedThin)
    (hP_res_fresh : ∀ j : Fin 5, j ≠ inIdx →
      P.resIdx j ≠ idxT ∧ P.resIdx j ∉ rp.usedRes) :
    ∃ tpLen : ℕ, tpLen ≤ 2 * H W.card ∧
      ∃ (segBase segAlt : (subG G W).Walk rp.curPt P.ptC),
        segBase.IsPath ∧ segAlt.IsPath ∧
        segBase.length = tpLen + travBase.length ∧
        segAlt.length = tpLen + travAlt.length ∧
        (∀ k (hk : k ≤ rp.maxFlips), ∀ z ∈ (rp.pathOf k hk).support,
          z ∈ segBase.support → z = rp.curPt) ∧
        (∀ k (hk : k ≤ rp.maxFlips), ∀ z ∈ (rp.pathOf k hk).support,
          z ∈ segAlt.support → z = rp.curPt) ∧
        (∀ w ∈ segBase.support, w ≠ P.ptC →
          w ∈ P.thinVerts ∪ ({rp.curIdx, P.resIdx 0, P.resIdx 3} : Finset _).biUnion
            (fun i => (RS.res i).verts)) ∧
        (∀ w ∈ segAlt.support, w ≠ P.ptC →
          w ∈ P.thinVerts ∪ ({rp.curIdx, P.resIdx 0, P.resIdx 3} : Finset _).biUnion
            (fun i => (RS.res i).verts)) := by
  obtain ⟨tp, htp_path, htp_le, _⟩ :=
    (RS.res (P.resIdx inIdx)).treePath rp.curPt (h_in ▸ rp.hcurPt) ptIn hptIn
  let tpW : (subG G W).Walk rp.curPt ptIn := tp.mapLe (subG_mono G (RS.res (P.resIdx inIdx)).verts_sub_W)
  have htpW_sub : ∀ z ∈ tpW.support, z ∈ (RS.res (P.resIdx inIdx)).verts := by
    intro z hz; rw [walk_support_mapLe] at hz
    exact walk_support_subset_of_subG tp (h_in ▸ rp.hcurPt) z hz
  have hmk : ∀ (tr : (subG G W).Walk ptIn P.ptC), tr.IsPath →
      (∀ w ∈ tr.support, w ≠ ptIn → w ≠ P.ptC →
        w ∈ P.thinVerts ∪ (RS.res (P.resIdx 0)).verts ∪ (RS.res (P.resIdx 3)).verts) →
      (tpW.append tr).IsPath ∧
      (∀ k (hk : k ≤ rp.maxFlips), ∀ z ∈ (rp.pathOf k hk).support,
        z ∈ (tpW.append tr).support → z = rp.curPt) ∧
      (∀ w ∈ (tpW.append tr).support, w ≠ P.ptC →
        w ∈ P.thinVerts ∪ ({rp.curIdx, P.resIdx 0, P.resIdx 3} : Finset _).biUnion
          (fun i => (RS.res i).verts)) := by
    intro tr htr_p htr_i
    have hne_0 : P.resIdx inIdx ≠ P.resIdx 0 := fun h => h_in_ne_034.1 (P.resIdx_inj h)
    have hne_3 : P.resIdx inIdx ≠ P.resIdx 3 := fun h => h_in_ne_034.2.1 (P.resIdx_inj h)
    have hne_4 : P.resIdx inIdx ≠ P.resIdx 4 := fun h => h_in_ne_034.2.2 (P.resIdx_inj h)
    have hp_app : (tpW.append tr).IsPath := by
      apply isPath_append_of_disj (htp_path.mapLe _) htr_p
      intro z h1 h2
      by_contra hne
      have hz_in := htpW_sub z h1
      have hzc : z ≠ P.ptC := fun h =>
        Finset.disjoint_left.mp (RS.disjoint _ _ hne_4) hz_in (h ▸ P.hptC)
      rcases Finset.mem_union.mp (htr_i z h2 hne hzc) with h12 | h3
      · rcases Finset.mem_union.mp h12 with hth | h0
        · exact Finset.disjoint_left.mp P.thinVerts_disj_res hth
            (Finset.mem_biUnion.mpr ⟨P.resIdx inIdx, Finset.mem_univ _, hz_in⟩)
        · exact Finset.disjoint_left.mp (RS.disjoint _ _ hne_0) hz_in h0
      · exact Finset.disjoint_left.mp (RS.disjoint _ _ hne_3) hz_in h3
    refine ⟨hp_app, ?_, ?_⟩
    · intro k hk z h1 h2
      by_contra hne_cur
      have hne_x : z ≠ rp.xStart := by
        rintro rfl
        rcases walk_support_append_mem _ _ h2 with htp | htr
        · exact Finset.disjoint_left.mp (RS.disjoint idxT rp.curIdx rp.hcur_ne_T.symm)
            rp.hxStart (h_in.symm ▸ htpW_sub _ htp)
        · by_cases hzi : rp.xStart = ptIn
          · exact Finset.disjoint_left.mp (RS.disjoint idxT rp.curIdx rp.hcur_ne_T.symm)
              rp.hxStart (h_in.symm ▸ (hzi ▸ hptIn))
          · by_cases hzc : rp.xStart = P.ptC
            · exact Finset.disjoint_left.mp (RS.disjoint idxT (P.resIdx 4) (hP_res_fresh 4 h_in_ne_034.2.2.symm).1.symm)
                rp.hxStart (hzc ▸ P.hptC)
            · rcases Finset.mem_union.mp (htr_i _ htr hzi hzc) with h12 | h3
              · rcases Finset.mem_union.mp h12 with hth | h0
                · exact Finset.disjoint_left.mp P.thinVerts_disj_res hth
                    (Finset.mem_biUnion.mpr ⟨idxT, Finset.mem_univ _, rp.hxStart⟩)
                · exact Finset.disjoint_left.mp (RS.disjoint idxT (P.resIdx 0) (hP_res_fresh 0 h_in_ne_034.1.symm).1.symm)
                    rp.hxStart h0
              · exact Finset.disjoint_left.mp (RS.disjoint idxT (P.resIdx 3) (hP_res_fresh 3 h_in_ne_034.2.1.symm).1.symm)
                  rp.hxStart h3
      have hint := rp.pathOf_int k hk z h1 hne_x hne_cur
      rcases walk_support_append_mem _ _ h2 with htp | htr
      · have hzcur : z ∈ (RS.res rp.curIdx).verts := h_in.symm ▸ htpW_sub z htp
        rcases Finset.mem_union.mp hint with hth | hres
        · exact Finset.disjoint_left.mp rp.usedThin_disj_res hth
            (Finset.mem_biUnion.mpr ⟨rp.curIdx, Finset.mem_univ _, hzcur⟩)
        · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hzj⟩
          exact Finset.disjoint_left.mp (RS.disjoint j rp.curIdx (fun h => rp.hcur_not_used (h ▸ hj))) hzj hzcur
      · by_cases hzi : z = ptIn
        · have hzcur : z ∈ (RS.res rp.curIdx).verts := h_in.symm ▸ (hzi ▸ hptIn)
          rcases Finset.mem_union.mp hint with hth | hres
          · exact Finset.disjoint_left.mp rp.usedThin_disj_res hth
              (Finset.mem_biUnion.mpr ⟨rp.curIdx, Finset.mem_univ _, hzcur⟩)
          · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hzj⟩
            exact Finset.disjoint_left.mp (RS.disjoint j rp.curIdx (fun h => rp.hcur_not_used (h ▸ hj))) hzj hzcur
        · by_cases hzc : z = P.ptC
          · have hz4 : z ∈ (RS.res (P.resIdx 4)).verts := hzc ▸ P.hptC
            rcases Finset.mem_union.mp hint with hth | hres
            · exact Finset.disjoint_left.mp rp.usedThin_disj_res hth
                (Finset.mem_biUnion.mpr ⟨P.resIdx 4, Finset.mem_univ _, hz4⟩)
            · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hzj⟩
              exact Finset.disjoint_left.mp (RS.disjoint j (P.resIdx 4)
                (fun h => (hP_res_fresh 4 h_in_ne_034.2.2.symm).2 (h ▸ hj))) hzj hz4
          · rcases Finset.mem_union.mp (htr_i z htr hzi hzc) with h12 | h3
            · rcases Finset.mem_union.mp h12 with hthP | h0
              · rcases Finset.mem_union.mp hint with hthR | hresR
                · exact Finset.disjoint_left.mp hP_thin_disj hthP hthR
                · rcases Finset.mem_biUnion.mp hresR with ⟨j, _, hzj⟩
                  exact Finset.disjoint_left.mp P.thinVerts_disj_res hthP
                    (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, hzj⟩)
              · rcases Finset.mem_union.mp hint with hthR | hresR
                · exact Finset.disjoint_left.mp rp.usedThin_disj_res hthR
                    (Finset.mem_biUnion.mpr ⟨P.resIdx 0, Finset.mem_univ _, h0⟩)
                · rcases Finset.mem_biUnion.mp hresR with ⟨j, hj, hzj⟩
                  exact Finset.disjoint_left.mp (RS.disjoint j (P.resIdx 0)
                    (fun h => (hP_res_fresh 0 h_in_ne_034.1.symm).2 (h ▸ hj))) hzj h0
            · rcases Finset.mem_union.mp hint with hthR | hresR
              · exact Finset.disjoint_left.mp rp.usedThin_disj_res hthR
                  (Finset.mem_biUnion.mpr ⟨P.resIdx 3, Finset.mem_univ _, h3⟩)
              · rcases Finset.mem_biUnion.mp hresR with ⟨j, hj, hzj⟩
                exact Finset.disjoint_left.mp (RS.disjoint j (P.resIdx 3)
                  (fun h => (hP_res_fresh 3 h_in_ne_034.2.1.symm).2 (h ▸ hj))) hzj h3
    · intro w hw hwc
      rcases walk_support_append_mem _ _ hw with htp | htr
      · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
          ⟨rp.curIdx, by simp, h_in.symm ▸ htpW_sub w htp⟩)
      · by_cases hwi : w = ptIn
        · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
            ⟨rp.curIdx, by simp, h_in.symm ▸ (hwi ▸ hptIn)⟩)
        · rcases Finset.mem_union.mp (htr_i w htr hwi hwc) with h12 | h3
          · rcases Finset.mem_union.mp h12 with hth | h0
            · exact Finset.mem_union_left _ hth
            · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P.resIdx 0, by simp, h0⟩)
          · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P.resIdx 3, by simp, h3⟩)
  have h1 := hmk travBase hBase_path hBase_int
  have h2 := hmk travAlt hAlt_path hAlt_int
  refine ⟨tpW.length, by simpa [tpW, walk_length_mapLe] using htp_le,
    tpW.append travBase, tpW.append travAlt, h1.1, h2.1,
    SimpleGraph.Walk.length_append _ _, SimpleGraph.Walk.length_append _ _,
    h1.2.1, h2.2.1, h1.2.2, h2.2.2⟩

/-- Append one equal-length switch pair `(P₁, P₂)` (`P₁.cycLen = P₂.cycLen`) to a `RoutePrefix`:
    uses 2 connectors (`curIdx → P₁.resIdx 1`, `P₁.resIdx 4 → P₂.resIdx 2`), increases `maxFlips`
    by 1 (giving exact `+2` adjustability!), increases `baseLen` by `≤ 8 * D W.card`, and ends at
    `P₂.resIdx 4`. -/
private lemma routePrefix_append_pair (G : SimpleGraph V) {W Xforb : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W) {idxT : Fin (tRes W.card)}
    (rp : RoutePrefix G W RS idxT)
    (P₁ P₂ : Piece G W RS) (heq_cyc : P₁.cycLen = P₂.cycLen)
    (hXforb_room : (Xforb.card : ℝ) + (2 * (H W.card + 1) + 2) ≤ (L W.card : ℝ) ^ 40)
    (hrp_in_X : rp.usedThin ⊆ Xforb)
    (hP₁_in_X : P₁.thinVerts ⊆ Xforb)
    (hP₂_in_X : P₂.thinVerts ⊆ Xforb)
    (hP₁_disj : Disjoint P₁.thinVerts rp.usedThin)
    (hP₂_disj : Disjoint P₂.thinVerts rp.usedThin)
    (hP12_thin : Disjoint P₁.thinVerts P₂.thinVerts)
    (hP₁_res_fresh : ∀ j : Fin 5, P₁.resIdx j ≠ idxT ∧ P₁.resIdx j ≠ rp.curIdx ∧ P₁.resIdx j ∉ rp.usedRes)
    (hP₂_res_fresh : ∀ j : Fin 5, P₂.resIdx j ≠ idxT ∧ P₂.resIdx j ≠ rp.curIdx ∧ P₂.resIdx j ∉ rp.usedRes)
    (hP12_res : ∀ i j : Fin 5, P₁.resIdx i ≠ P₂.resIdx j) :
    ∃ (rp' : RoutePrefix G W RS idxT) (cThin : Finset V),
      rp'.curIdx = P₂.resIdx 4 ∧
      rp'.maxFlips = rp.maxFlips + 1 ∧
      rp'.baseLen ≤ rp.baseLen + 8 * D W.card ∧
      cThin.card ≤ 2 * (2 * (H W.card + 1) + 2) ∧
      Disjoint cThin Xforb ∧
      Disjoint cThin RS.allVerts ∧
      rp'.usedThin = rp.usedThin ∪ P₁.thinVerts ∪ P₂.thinVerts ∪ cThin ∧
      rp'.usedRes = rp.usedRes ∪ {rp.curIdx, P₁.resIdx 0, P₁.resIdx 1, P₁.resIdx 3, P₁.resIdx 4,
        P₂.resIdx 0, P₂.resIdx 2, P₂.resIdx 3} := by
  -- Step A: connector from `rp.curIdx` to `P₁.resIdx 1`:
  have hX1_le : (Xforb.card : ℝ) ≤ (L W.card : ℝ) ^ 40 := by
    have : (0 : ℝ) ≤ 2 * (H W.card + 1) + 2 := by positivity
    linarith
  obtain ⟨rp1, c1, hcur1, hfl1, _, hlen1, hc1_card, hc1_disjX, hc1_disjR, hth1, hres1⟩ :=
    routePrefix_step G hW hOk RS rp hX1_le hrp_in_X (P₁.resIdx 1)
      (hP₁_res_fresh 1).2.1 (hP₁_res_fresh 1).1 (hP₁_res_fresh 1).2.2
  -- Step B: traverse `P₁` in AC mode (`acLong` base, `acShort` alt):
  have hP1_disj_rp1 : Disjoint P₁.thinVerts rp1.usedThin := by
    rw [hth1, Finset.disjoint_union_right]
    exact ⟨hP₁_disj, (Disjoint.mono_right hP₁_in_X hc1_disjX).symm⟩
  have hP1_fresh1 : ∀ j : Fin 5, j ≠ 1 → P₁.resIdx j ≠ idxT ∧ P₁.resIdx j ∉ rp1.usedRes := by
    intro j hj
    rw [hres1, Finset.mem_insert, not_or]
    exact ⟨(hP₁_res_fresh j).1, (hP₁_res_fresh j).2.1, (hP₁_res_fresh j).2.2⟩
  obtain ⟨tp1Len, htp1_le, seg1Base, seg1Alt, hs1Bp, hs1Ap, hs1Bl, hs1Al,
    hs1B_d, hs1A_d, hs1B_i, hs1A_i⟩ :=
    routePrefix_traverse_piece G RS rp1 P₁ 1 hcur1 (by decide) P₁.ptA P₁.hptA
      P₁.acLong P₁.acShort P₁.acLong_path P₁.acShort_path P₁.acLong_int P₁.acShort_int
      hP1_disj_rp1 hP1_fresh1
  -- Step C: connector from `P₁.resIdx 4` to `P₂.resIdx 2`, avoiding `Xforb ∪ c1`!
  let X2 := Xforb ∪ c1
  have hX2_le : (X2.card : ℝ) ≤ (L W.card : ℝ) ^ 40 := by
    have h1 : X2.card ≤ Xforb.card + (2 * (H W.card + 1) + 2) :=
      le_trans (Finset.card_union_le _ _) (Nat.add_le_add_left hc1_card _)
    have h1R : (X2.card : ℝ) ≤ (Xforb.card : ℝ) + (2 * (H W.card + 1) + 2) := by exact_mod_cast h1
    linarith only [h1R, hXforb_room]
  obtain ⟨u1, hu1, v2, hv2, conn2, hconn2_p, _, hconn2_le, hconn2_i⟩ :=
    connection_rule G hW hOk RS (hP12_res 4 2) hX2_le
  obtain ⟨tpC1, htpC1_p, htpC1_le, _⟩ := (RS.res (P₁.resIdx 4)).treePath P₁.ptC P₁.hptC u1 hu1
  obtain ⟨tpB2, htpB2_p, htpB2_le, _⟩ := (RS.res (P₂.resIdx 2)).treePath v2 hv2 P₂.ptB P₂.hptB
  let tpC1W : (subG G W).Walk P₁.ptC u1 := tpC1.mapLe (subG_mono G (RS.res (P₁.resIdx 4)).verts_sub_W)
  let tpB2W : (subG G W).Walk v2 P₂.ptB := tpB2.mapLe (subG_mono G (RS.res (P₂.resIdx 2)).verts_sub_W)
  let c2 : Finset V := conn2.support.toFinset \ RS.allVerts
  have hc2_card : c2.card ≤ 2 * (H W.card + 1) + 2 := by
    have h1 : c2.card ≤ conn2.support.toFinset.card := Finset.card_le_card Finset.sdiff_subset
    have h2 := walk_support_toFinset_card_le conn2
    omega
  have hc2_disjX2 : Disjoint c2 X2 := by
    rw [Finset.disjoint_left]; intro z hz hzX
    rcases Finset.mem_sdiff.mp hz with ⟨hzc, hnr⟩
    have hzu : z ≠ u1 := fun h => hnr (Finset.mem_biUnion.mpr ⟨P₁.resIdx 4, Finset.mem_univ _, h ▸ hu1⟩)
    have hzv : z ≠ v2 := fun h => hnr (Finset.mem_biUnion.mpr ⟨P₂.resIdx 2, Finset.mem_univ _, h ▸ hv2⟩)
    exact (hconn2_i z (List.mem_toFinset.mp hzc) hzu hzv).1 hzX
  have hmid_bridge : (tpC1W.append (conn2.append tpB2W)).IsPath := by
    have hct : (conn2.append tpB2W).IsPath := by
      apply isPath_append_of_disj hconn2_p (htpB2_p.mapLe _)
      intro z h1 h2; by_contra hzv
      have hz2 : z ∈ (RS.res (P₂.resIdx 2)).verts := by
        rw [walk_support_mapLe] at h2; exact walk_support_subset_of_subG tpB2 hv2 z h2
      have hzu : z ≠ u1 := fun h =>
        Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 4 2)) (h ▸ hu1) hz2
      exact (hconn2_i z h1 hzu hzv).2 (Finset.mem_biUnion.mpr ⟨P₂.resIdx 2, Finset.mem_univ _, hz2⟩)
    apply isPath_append_of_disj (htpC1_p.mapLe _) hct
    intro z h1 h2; by_contra hzu
    have hz4 : z ∈ (RS.res (P₁.resIdx 4)).verts := by
      rw [walk_support_mapLe] at h1; exact walk_support_subset_of_subG tpC1 P₁.hptC z h1
    rcases walk_support_append_mem _ _ h2 with hc | ht2
    · have hzv : z ≠ v2 := fun h =>
        Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 4 2)) hz4 (h ▸ hv2)
      exact (hconn2_i z hc hzu hzv).2 (Finset.mem_biUnion.mpr ⟨P₁.resIdx 4, Finset.mem_univ _, hz4⟩)
    · rw [walk_support_mapLe] at ht2
      exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 4 2)) hz4
        (walk_support_subset_of_subG tpB2 hv2 z ht2)
  let mid : (subG G W).Walk P₁.ptC P₂.ptB := tpC1W.append (conn2.append tpB2W)
  -- Helper: assemble `fullBase = seg1Base ++ mid ++ P₂.bcShort` and `fullAlt = seg1Alt ++ mid ++ P₂.bcLong`!
  -- Show BOTH `fullBase` and `fullAlt` are simple paths from `rp1.curPt` to `P₂.ptC`, disjoint from
  -- `rp1.pathOf k` except at `rp1.curPt`!
  have hmid_verts : ∀ w ∈ mid.support, w ∈ (RS.res (P₁.resIdx 4)).verts ∨
      w ∈ (RS.res (P₂.resIdx 2)).verts ∨ (w ∈ c2 ∧ w ∉ X2 ∧ w ∉ RS.allVerts) := by
    intro w hw
    rcases walk_support_append_mem _ _ hw with h1 | h2
    · rw [walk_support_mapLe] at h1; exact Or.inl (walk_support_subset_of_subG tpC1 P₁.hptC w h1)
    · rcases walk_support_append_mem _ _ h2 with hc | ht2
      · by_cases hwu : w = u1
        · exact Or.inl (hwu ▸ hu1)
        · by_cases hwv : w = v2
          · exact Or.inr (Or.inl (hwv ▸ hv2))
          · rcases hconn2_i w hc hwu hwv with ⟨hnx, hnr⟩
            exact Or.inr (Or.inr ⟨Finset.mem_sdiff.mpr ⟨List.mem_toFinset.mpr hc, hnr⟩, hnx, hnr⟩)
      · rw [walk_support_mapLe] at ht2
        exact Or.inr (Or.inl (walk_support_subset_of_subG tpB2 hv2 w ht2))
  have hmk_full : ∀ (s1 : (subG G W).Walk rp1.curPt P₁.ptC) (s2 : (subG G W).Walk P₂.ptB P₂.ptC),
      s1.IsPath → s2.IsPath →
      (∀ k (hk : k ≤ rp1.maxFlips), ∀ z ∈ (rp1.pathOf k hk).support, z ∈ s1.support → z = rp1.curPt) →
      (∀ w ∈ s1.support, w ≠ P₁.ptC →
        w ∈ P₁.thinVerts ∪ ({rp1.curIdx, P₁.resIdx 0, P₁.resIdx 3} : Finset _).biUnion
          (fun i => (RS.res i).verts)) →
      (∀ w ∈ s2.support, w ≠ P₂.ptB → w ≠ P₂.ptC →
        w ∈ P₂.thinVerts ∪ (RS.res (P₂.resIdx 0)).verts ∪ (RS.res (P₂.resIdx 3)).verts) →
      (s1.append (mid.append s2)).IsPath ∧
      (∀ k (hk : k ≤ rp1.maxFlips), ∀ z ∈ (rp1.pathOf k hk).support,
        z ∈ (s1.append (mid.append s2)).support → z = rp1.curPt) ∧
      (∀ w ∈ (s1.append (mid.append s2)).support, w ≠ P₂.ptC →
        w ∈ (P₁.thinVerts ∪ P₂.thinVerts ∪ c2) ∪
          ({P₁.resIdx 0, P₁.resIdx 1, P₁.resIdx 3, P₁.resIdx 4, P₂.resIdx 0, P₂.resIdx 2, P₂.resIdx 3} : Finset _).biUnion
            (fun i => (RS.res i).verts)) := by
    intro s1 s2 hs1p hs2p hs1d hs1i hs2i
    have hmid_s2 : (mid.append s2).IsPath := by
      apply isPath_append_of_disj hmid_bridge hs2p
      intro z h1 h2; by_contra hzb
      have hzc : z ≠ P₂.ptC := by
        rintro rfl
        rcases hmid_verts _ h1 with hz4 | hz2 | ⟨_, _, hnr⟩
        · exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 4 4)) hz4 P₂.hptC
        · exact Finset.disjoint_left.mp (RS.disjoint _ _ (fun h => by have := P₂.resIdx_inj h; cases this)) hz2 P₂.hptC
        · exact hnr (Finset.mem_biUnion.mpr ⟨P₂.resIdx 4, Finset.mem_univ _, P₂.hptC⟩)
      rcases Finset.mem_union.mp (hs2i z h2 hzb hzc) with hth0 | h3
      · rcases Finset.mem_union.mp hth0 with hth2 | h0
        · rcases hmid_verts z h1 with hz4 | hz2 | ⟨_, hnx, _⟩
          · exact Finset.disjoint_left.mp P₂.thinVerts_disj_res hth2
              (Finset.mem_biUnion.mpr ⟨P₁.resIdx 4, Finset.mem_univ _, hz4⟩)
          · exact Finset.disjoint_left.mp P₂.thinVerts_disj_res hth2
              (Finset.mem_biUnion.mpr ⟨P₂.resIdx 2, Finset.mem_univ _, hz2⟩)
          · exact hnx (Finset.mem_union_left _ (hP₂_in_X hth2))
        · rcases hmid_verts z h1 with hz4 | hz2 | ⟨_, _, hnr⟩
          · exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 4 0)) hz4 h0
          · exact Finset.disjoint_left.mp (RS.disjoint _ _ (fun h => by have := P₂.resIdx_inj h; cases this)) hz2 h0
          · exact hnr (Finset.mem_biUnion.mpr ⟨P₂.resIdx 0, Finset.mem_univ _, h0⟩)
      · rcases hmid_verts z h1 with hz4 | hz2 | ⟨_, _, hnr⟩
        · exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 4 3)) hz4 h3
        · exact Finset.disjoint_left.mp (RS.disjoint _ _ (fun h => by have := P₂.resIdx_inj h; cases this)) hz2 h3
        · exact hnr (Finset.mem_biUnion.mpr ⟨P₂.resIdx 3, Finset.mem_univ _, h3⟩)
    have hfull_p : (s1.append (mid.append s2)).IsPath := by
      apply isPath_append_of_disj hs1p hmid_s2
      intro z h1 h2; by_contra hzc1
      have h1v := hs1i z h1 hzc1
      rw [hcur1] at h1v
      rcases walk_support_append_mem _ _ h2 with hm | hs
      · rcases hmid_verts z hm with hz4 | hz2 | ⟨_, hnx, hnr⟩
        · rcases Finset.mem_union.mp h1v with hth1 | hres1'
          · exact Finset.disjoint_left.mp P₁.thinVerts_disj_res hth1
              (Finset.mem_biUnion.mpr ⟨P₁.resIdx 4, Finset.mem_univ _, hz4⟩)
          · rcases Finset.mem_biUnion.mp hres1' with ⟨j, hj, hzj⟩
            simp only [Finset.mem_insert, Finset.mem_singleton] at hj
            rcases hj with rfl | rfl | rfl <;>
              exact Finset.disjoint_left.mp (RS.disjoint _ _ (fun h => by have := P₁.resIdx_inj h; cases this)) hzj hz4
        · rcases Finset.mem_union.mp h1v with hth1 | hres1'
          · exact Finset.disjoint_left.mp P₁.thinVerts_disj_res hth1
              (Finset.mem_biUnion.mpr ⟨P₂.resIdx 2, Finset.mem_univ _, hz2⟩)
          · rcases Finset.mem_biUnion.mp hres1' with ⟨j, hj, hzj⟩
            simp only [Finset.mem_insert, Finset.mem_singleton] at hj
            rcases hj with rfl | rfl | rfl <;>
              exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res _ 2)) hzj hz2
        · rcases Finset.mem_union.mp h1v with hth1 | hres1'
          · exact hnx (Finset.mem_union_left _ (hP₁_in_X hth1))
          · rcases Finset.mem_biUnion.mp hres1' with ⟨j, _, hzj⟩
            exact hnr (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, hzj⟩)
      · by_cases hzb2 : z = P₂.ptB
        · rcases Finset.mem_union.mp h1v with hth1 | hres1'
          · exact Finset.disjoint_left.mp P₁.thinVerts_disj_res hth1
              (Finset.mem_biUnion.mpr ⟨P₂.resIdx 2, Finset.mem_univ _, hzb2 ▸ P₂.hptB⟩)
          · rcases Finset.mem_biUnion.mp hres1' with ⟨j, hj, hzj⟩
            simp only [Finset.mem_insert, Finset.mem_singleton] at hj
            rcases hj with rfl | rfl | rfl <;>
              exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res _ 2)) hzj (hzb2 ▸ P₂.hptB)
        · by_cases hzc2 : z = P₂.ptC
          · rcases Finset.mem_union.mp h1v with hth1 | hres1'
            · exact Finset.disjoint_left.mp P₁.thinVerts_disj_res hth1
                (Finset.mem_biUnion.mpr ⟨P₂.resIdx 4, Finset.mem_univ _, hzc2 ▸ P₂.hptC⟩)
            · rcases Finset.mem_biUnion.mp hres1' with ⟨j, hj, hzj⟩
              simp only [Finset.mem_insert, Finset.mem_singleton] at hj
              rcases hj with rfl | rfl | rfl <;>
                exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res _ 4)) hzj (hzc2 ▸ P₂.hptC)
          · rcases Finset.mem_union.mp (hs2i z hs hzb2 hzc2) with hth0 | h3
            · rcases Finset.mem_union.mp hth0 with hth2 | h0
              · rcases Finset.mem_union.mp h1v with hth1 | hres1'
                · exact Finset.disjoint_left.mp hP12_thin hth1 hth2
                · rcases Finset.mem_biUnion.mp hres1' with ⟨j, _, hzj⟩
                  exact Finset.disjoint_left.mp P₂.thinVerts_disj_res hth2
                    (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, hzj⟩)
              · rcases Finset.mem_union.mp h1v with hth1 | hres1'
                · exact Finset.disjoint_left.mp P₁.thinVerts_disj_res hth1
                    (Finset.mem_biUnion.mpr ⟨P₂.resIdx 0, Finset.mem_univ _, h0⟩)
                · rcases Finset.mem_biUnion.mp hres1' with ⟨j, hj, hzj⟩
                  simp only [Finset.mem_insert, Finset.mem_singleton] at hj
                  rcases hj with rfl | rfl | rfl <;>
                    exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res _ 0)) hzj h0
            · rcases Finset.mem_union.mp h1v with hth1 | hres1'
              · exact Finset.disjoint_left.mp P₁.thinVerts_disj_res hth1
                  (Finset.mem_biUnion.mpr ⟨P₂.resIdx 3, Finset.mem_univ _, h3⟩)
              · rcases Finset.mem_biUnion.mp hres1' with ⟨j, hj, hzj⟩
                simp only [Finset.mem_insert, Finset.mem_singleton] at hj
                rcases hj with rfl | rfl | rfl <;>
                  exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res _ 3)) hzj h3
    refine ⟨hfull_p, ?_, ?_⟩
    · intro k hk z h1 h2
      rcases walk_support_append_mem _ _ h2 with hs1m | h2'
      · exact hs1d k hk z h1 hs1m
      · exfalso
        -- `z ∈ (mid.append s2).support`, whereas `z ∈ (rp1.pathOf k hk).support` lies in
        -- `res(idxT) ∪ res(rp1.curIdx = P₁.resIdx 1) ∪ rp1.usedThin ∪ rp1.usedRes`!
        have hzx : z ≠ rp1.xStart := by
          rintro rfl
          rcases walk_support_append_mem _ _ h2' with hm | hs
          · rcases hmid_verts _ hm with hz4 | hz2 | ⟨_, _, hnr⟩
            · exact Finset.disjoint_left.mp (RS.disjoint idxT (P₁.resIdx 4) (hP₁_res_fresh 4).1.symm) rp1.hxStart hz4
            · exact Finset.disjoint_left.mp (RS.disjoint idxT (P₂.resIdx 2) (hP₂_res_fresh 2).1.symm) rp1.hxStart hz2
            · exact hnr (Finset.mem_biUnion.mpr ⟨idxT, Finset.mem_univ _, rp1.hxStart⟩)
          · by_cases hzb : rp1.xStart = P₂.ptB
            · exact Finset.disjoint_left.mp (RS.disjoint idxT (P₂.resIdx 2) (hP₂_res_fresh 2).1.symm) rp1.hxStart (hzb ▸ P₂.hptB)
            · by_cases hzc : rp1.xStart = P₂.ptC
              · exact Finset.disjoint_left.mp (RS.disjoint idxT (P₂.resIdx 4) (hP₂_res_fresh 4).1.symm) rp1.hxStart (hzc ▸ P₂.hptC)
              · rcases Finset.mem_union.mp (hs2i _ hs hzb hzc) with hth0 | h3
                · rcases Finset.mem_union.mp hth0 with hth2 | h0
                  · exact Finset.disjoint_left.mp P₂.thinVerts_disj_res hth2
                      (Finset.mem_biUnion.mpr ⟨idxT, Finset.mem_univ _, rp1.hxStart⟩)
                  · exact Finset.disjoint_left.mp (RS.disjoint idxT (P₂.resIdx 0) (hP₂_res_fresh 0).1.symm) rp1.hxStart h0
                · exact Finset.disjoint_left.mp (RS.disjoint idxT (P₂.resIdx 3) (hP₂_res_fresh 3).1.symm) rp1.hxStart h3
        have hzcur : z ≠ rp1.curPt := by
          rintro rfl
          have h1c : rp1.curPt ∈ (RS.res (P₁.resIdx 1)).verts := hcur1 ▸ rp1.hcurPt
          rcases walk_support_append_mem _ _ h2' with hm | hs
          · rcases hmid_verts _ hm with hz4 | hz2 | ⟨_, _, hnr⟩
            · exact Finset.disjoint_left.mp (RS.disjoint _ _ (fun h => by have := P₁.resIdx_inj h; cases this)) h1c hz4
            · exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 1 2)) h1c hz2
            · exact hnr (Finset.mem_biUnion.mpr ⟨P₁.resIdx 1, Finset.mem_univ _, h1c⟩)
          · by_cases hzb : rp1.curPt = P₂.ptB
            · exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 1 2)) h1c (hzb ▸ P₂.hptB)
            · by_cases hzc : rp1.curPt = P₂.ptC
              · exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 1 4)) h1c (hzc ▸ P₂.hptC)
              · rcases Finset.mem_union.mp (hs2i _ hs hzb hzc) with hth0 | h3
                · rcases Finset.mem_union.mp hth0 with hth2 | h0
                  · exact Finset.disjoint_left.mp P₂.thinVerts_disj_res hth2
                      (Finset.mem_biUnion.mpr ⟨P₁.resIdx 1, Finset.mem_univ _, h1c⟩)
                  · exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 1 0)) h1c h0
                · exact Finset.disjoint_left.mp (RS.disjoint _ _ (hP12_res 1 3)) h1c h3
        have hint := rp1.pathOf_int k hk z h1 hzx hzcur
        have hrp1_in_X2 : rp1.usedThin ⊆ X2 := by
          rw [hth1]; exact Finset.union_subset_union_left hrp_in_X
        have hnot_rp1_res : ∀ idx : Fin (tRes W.card), idx ≠ rp.curIdx → idx ∉ rp.usedRes →
            z ∈ (RS.res idx).verts → False := by
          intro idx hi1 hi2 hzidx
          rcases Finset.mem_union.mp hint with hth | hres
          · exact Finset.disjoint_left.mp rp1.usedThin_disj_res hth
              (Finset.mem_biUnion.mpr ⟨idx, Finset.mem_univ _, hzidx⟩)
          · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hzj⟩
            rw [hres1, Finset.mem_insert] at hj
            have hjne : j ≠ idx := by rintro rfl; rcases hj with rfl | h <;> contradiction
            exact Finset.disjoint_left.mp (RS.disjoint j idx hjne) hzj hzidx
        rcases walk_support_append_mem _ _ h2' with hm | hs
        · rcases hmid_verts z hm with hz4 | hz2 | ⟨_, hnx, hnr⟩
          · exact hnot_rp1_res (P₁.resIdx 4) (hP₁_res_fresh 4).2.1 (hP₁_res_fresh 4).2.2 hz4
          · exact hnot_rp1_res (P₂.resIdx 2) (hP₂_res_fresh 2).2.1 (hP₂_res_fresh 2).2.2 hz2
          · rcases Finset.mem_union.mp hint with hth | hres
            · exact hnx (hrp1_in_X2 hth)
            · rcases Finset.mem_biUnion.mp hres with ⟨j, _, hzj⟩
              exact hnr (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, hzj⟩)
        · by_cases hzb : z = P₂.ptB
          · exact hnot_rp1_res (P₂.resIdx 2) (hP₂_res_fresh 2).2.1 (hP₂_res_fresh 2).2.2 (hzb ▸ P₂.hptB)
          · by_cases hzc : z = P₂.ptC
            · exact hnot_rp1_res (P₂.resIdx 4) (hP₂_res_fresh 4).2.1 (hP₂_res_fresh 4).2.2 (hzc ▸ P₂.hptC)
            · rcases Finset.mem_union.mp (hs2i z hs hzb hzc) with hth0 | h3
              · rcases Finset.mem_union.mp hth0 with hth2 | h0
                · rcases Finset.mem_union.mp hint with hth | hres
                  · rw [hth1, Finset.mem_union] at hth
                    rcases hth with hthr | hc1m
                    · exact Finset.disjoint_left.mp hP₂_disj hth2 hthr
                    · exact Finset.disjoint_left.mp hc1_disjX hc1m (hP₂_in_X hth2)
                  · rcases Finset.mem_biUnion.mp hres with ⟨j, _, hzj⟩
                    exact Finset.disjoint_left.mp P₂.thinVerts_disj_res hth2
                      (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, hzj⟩)
                · exact hnot_rp1_res (P₂.resIdx 0) (hP₂_res_fresh 0).2.1 (hP₂_res_fresh 0).2.2 h0
              · exact hnot_rp1_res (P₂.resIdx 3) (hP₂_res_fresh 3).2.1 (hP₂_res_fresh 3).2.2 h3
    · intro w hw hwc2
      rcases walk_support_append_mem _ _ hw with hs1m | h2'
      · by_cases hwc1 : w = P₁.ptC
        · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₁.resIdx 4, by simp, hwc1 ▸ P₁.hptC⟩)
        · have h1v := hs1i w hs1m hwc1; rw [hcur1] at h1v
          rcases Finset.mem_union.mp h1v with hth | hres
          · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ hth))
          · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hwj⟩
            simp only [Finset.mem_insert, Finset.mem_singleton] at hj
            rcases hj with rfl | rfl | rfl
            · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₁.resIdx 1, by simp, hwj⟩)
            · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₁.resIdx 0, by simp, hwj⟩)
            · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₁.resIdx 3, by simp, hwj⟩)
      · rcases walk_support_append_mem _ _ h2' with hm | hs
        · rcases hmid_verts w hm with hw4 | hw2 | ⟨hwc, _, _⟩
          · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₁.resIdx 4, by simp, hw4⟩)
          · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₂.resIdx 2, by simp, hw2⟩)
          · exact Finset.mem_union_left _ (Finset.mem_union_right _ hwc)
        · by_cases hwb : w = P₂.ptB
          · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₂.resIdx 2, by simp, hwb ▸ P₂.hptB⟩)
          · rcases Finset.mem_union.mp (hs2i w hs hwb hwc2) with hth0 | h3
            · rcases Finset.mem_union.mp hth0 with hth2 | h0
              · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ hth2))
              · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₂.resIdx 0, by simp, h0⟩)
            · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨P₂.resIdx 3, by simp, h3⟩)
  let fullBase : (subG G W).Walk rp1.curPt P₂.ptC := seg1Base.append (mid.append P₂.bcShort)
  let fullAlt : (subG G W).Walk rp1.curPt P₂.ptC := seg1Alt.append (mid.append P₂.bcLong)
  have hFB := hmk_full seg1Base P₂.bcShort hs1Bp P₂.bcShort_path hs1B_d hs1B_i P₂.bcShort_int
  have hFA := hmk_full seg1Alt P₂.bcLong hs1Ap P₂.bcLong_path hs1A_d hs1A_i P₂.bcLong_int
  have hdiff2 : fullAlt.length = fullBase.length + 2 := by
    have h1 : fullBase.length = tp1Len + (P₁.stemA + (P₁.cycLen - 2) + P₁.stemC) +
        mid.length + (P₂.stemB + 1 + P₂.stemC) := by
      simp only [fullBase, SimpleGraph.Walk.length_append, hs1Bl, P₁.acLong_len, P₂.bcShort_len]; omega
    have h2 : fullAlt.length = tp1Len + (P₁.stemA + 2 + P₁.stemC) +
        mid.length + (P₂.stemB + (P₂.cycLen - 1) + P₂.stemC) := by
      simp only [fullAlt, SimpleGraph.Walk.length_append, hs1Al, P₁.acShort_len, P₂.bcLong_len]; omega
    have hc1 := P₁.cycLen_ge
    omega
  have hFB_le : fullBase.length ≤ 6 * D W.card := by
    have h1 : fullBase.length = tp1Len + P₁.acLong.length + mid.length + P₂.bcShort.length := by
      simp only [fullBase, SimpleGraph.Walk.length_append, hs1Bl]; omega
    have hmid_le : mid.length ≤ 3 * D W.card := by
      have hm : mid.length = tpC1.length + conn2.length + tpB2.length := by
        simp only [mid, tpC1W, tpB2W, SimpleGraph.Walk.length_append, walk_length_mapLe]; omega
      have htd := hOk.tree_diam_le_D
      have hst := hOk.step_le_2D
      omega
    have htd := hOk.tree_diam_le_D
    have hp1 := P₁.stem_sum_le
    have hp2 := P₂.stem_sum_le
    have hl1 := P₁.acLong_len
    have hl2 := P₂.bcShort_len
    have hc1 := P₁.cycLen_ge
    have hc2 := P₂.cycLen_ge
    omega
  let newThin := rp.usedThin ∪ P₁.thinVerts ∪ P₂.thinVerts ∪ (c1 ∪ c2)
  let newRes := rp.usedRes ∪ {rp.curIdx, P₁.resIdx 0, P₁.resIdx 1, P₁.resIdx 3, P₁.resIdx 4,
    P₂.resIdx 0, P₂.resIdx 2, P₂.resIdx 3}
  let hpathOf : ∀ k (hk : k ≤ rp.maxFlips + 1), (subG G W).Walk rp1.xStart P₂.ptC := fun k hk =>
    if hle : k ≤ rp.maxFlips then
      (rp1.pathOf k (hfl1 ▸ hle)).append fullBase
    else
      (rp1.pathOf rp.maxFlips (le_of_eq hfl1.symm)).append fullAlt
  refine ⟨{
    xStart := rp1.xStart
    hxStart := rp1.hxStart
    curIdx := P₂.resIdx 4
    hcur_ne_T := (hP₂_res_fresh 4).1
    curPt := P₂.ptC
    hcurPt := P₂.hptC
    maxFlips := rp.maxFlips + 1
    baseLen := rp1.baseLen + fullBase.length
    usedThin := newThin
    usedRes := newRes
    usedThin_disj_res := by
      refine Finset.disjoint_union_left.mpr ⟨Finset.disjoint_union_left.mpr
        ⟨Finset.disjoint_union_left.mpr ⟨rp.usedThin_disj_res, P₁.thinVerts_disj_res⟩,
          P₂.thinVerts_disj_res⟩,
        Finset.disjoint_union_left.mpr ⟨hc1_disjR, disjoint_sdiff_self_left⟩⟩
    hT_not_used := by
      simp only [newRes, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, not_or]
      exact ⟨rp.hT_not_used, rp.hcur_ne_T.symm, (hP₁_res_fresh 0).1.symm, (hP₁_res_fresh 1).1.symm,
        (hP₁_res_fresh 3).1.symm, (hP₁_res_fresh 4).1.symm, (hP₂_res_fresh 0).1.symm,
        (hP₂_res_fresh 2).1.symm, (hP₂_res_fresh 3).1.symm⟩
    hcur_not_used := by
      simp only [newRes, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, not_or]
      refine ⟨(hP₂_res_fresh 4).2.2, (hP₂_res_fresh 4).2.1,
        (hP12_res 0 4).symm, (hP12_res 1 4).symm, (hP12_res 3 4).symm, (hP12_res 4 4).symm,
        (fun h => by have := P₂.resIdx_inj h; cases this),
        (fun h => by have := P₂.resIdx_inj h; cases this),
        (fun h => by have := P₂.resIdx_inj h; cases this)⟩
    pathOf := hpathOf
    pathOf_isPath := by
      intro k hk
      dsimp only [hpathOf]
      split_ifs with hle
      · exact isPath_append_of_disj (rp1.pathOf_isPath k (hfl1 ▸ hle)) hFB.1 (hFB.2.1 k (hfl1 ▸ hle))
      · exact isPath_append_of_disj (rp1.pathOf_isPath rp.maxFlips (le_of_eq hfl1.symm)) hFA.1
          (hFA.2.1 rp.maxFlips (le_of_eq hfl1.symm))
    pathOf_len := by
      intro k hk
      dsimp only [hpathOf]
      split_ifs with hle
      · rw [SimpleGraph.Walk.length_append, rp1.pathOf_len k (hfl1 ▸ hle)]; omega
      · have hkeq : k = rp.maxFlips + 1 := by omega
        rw [SimpleGraph.Walk.length_append, rp1.pathOf_len rp.maxFlips (le_of_eq hfl1.symm), hdiff2]
        omega
    pathOf_int := by
      intro k hk w hw hwx hwc
      have hseg_in : ∀ (p1 : (subG G W).Walk rp1.xStart rp1.curPt)
          (p2 : (subG G W).Walk rp1.curPt P₂.ptC),
          (∀ z ∈ p1.support, z ≠ rp1.xStart → z ≠ rp1.curPt →
            z ∈ rp1.usedThin ∪ rp1.usedRes.biUnion (fun i => (RS.res i).verts)) →
          (∀ z ∈ p2.support, z ≠ P₂.ptC →
            z ∈ (P₁.thinVerts ∪ P₂.thinVerts ∪ c2) ∪
              ({P₁.resIdx 0, P₁.resIdx 1, P₁.resIdx 3, P₁.resIdx 4, P₂.resIdx 0, P₂.resIdx 2, P₂.resIdx 3} : Finset _).biUnion
                (fun i => (RS.res i).verts)) →
          w ∈ (p1.append p2).support →
          w ∈ newThin ∪ newRes.biUnion (fun i => (RS.res i).verts) := by
        intro p1 p2 hp1i hp2i hmem
        rcases walk_support_append_mem _ _ hmem with h1 | h2
        · by_cases hwcur : w = rp1.curPt
          · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
              ⟨P₁.resIdx 1, by simp [newRes], hwcur ▸ (hcur1 ▸ rp1.hcurPt)⟩)
          · rcases Finset.mem_union.mp (hp1i w h1 hwx hwcur) with hth | hres
            · rw [hth1, Finset.mem_union] at hth
              rcases hth with h1a | h1b
              · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ h1a)))
              · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_union_left _ h1b))
            · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hwj⟩
              rw [hres1, Finset.mem_insert] at hj
              refine Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨j, ?_, hwj⟩)
              rcases hj with rfl | hj'
              · simp [newRes]
              · exact Finset.mem_union_left _ hj'
        · rcases Finset.mem_union.mp (hp2i w h2 hwc) with hth | hres
          · rcases Finset.mem_union.mp hth with h12 | hc2m
            · rcases Finset.mem_union.mp h12 with h1a | h2a
              · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ h1a)))
              · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ h2a))
            · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_union_right _ hc2m))
          · rcases Finset.mem_biUnion.mp hres with ⟨j, hj, hwj⟩
            refine Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨j, ?_, hwj⟩)
            exact Finset.mem_union_right _ (Finset.mem_insert_of_mem hj)
      dsimp only [hpathOf] at hw
      split_ifs at hw with hle
      · exact hseg_in _ _ (rp1.pathOf_int k (hfl1 ▸ hle)) hFB.2.2 hw
      · exact hseg_in _ _ (rp1.pathOf_int rp.maxFlips (le_of_eq hfl1.symm)) hFA.2.2 hw
  }, c1 ∪ c2, rfl, rfl, (by dsimp only; omega),
    le_trans (Finset.card_union_le c1 c2) (by omega),
    Finset.disjoint_union_left.mpr ⟨hc1_disjX, Disjoint.mono_right Finset.subset_union_left hc2_disjX2⟩,
    Finset.disjoint_union_left.mpr ⟨hc1_disjR, disjoint_sdiff_self_left⟩,
    rfl, rfl⟩

/-- Construct a complete `AdjRoute` (`100 * D` adjustable pairs + auxiliary stepping into
    `[p/2 - 30D, p/2 - 26D]` + closing step into `idxT'`). -/
private lemma build_one_route (G : SimpleGraph V) {W Xbase : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    {idxT idxT' : Fin (tRes W.card)} (hTT' : idxT ≠ idxT')
    {p : ℕ} (hp_lo : 2 * (D W.card) ^ 3 ≤ p) (hp_hi : p ≤ 4 * (D W.card) ^ 3)
    (ℓ₀ : ℕ)
    (P1 P2 : Fin (100 * D W.card) → Piece G W RS)
    (hcyc1 : ∀ s, (P1 s).cycLen = ℓ₀)
    (hcyc2 : ∀ s, (P2 s).cycLen = ℓ₀)
    (aux : Fin (2 * (D W.card) ^ 3) → Fin (tRes W.card))
    (haux_inj : Function.Injective aux)
    (haux_no_T : ∀ s, aux s ≠ idxT ∧ aux s ≠ idxT')
    (hP_thin_in : ∀ s, (P1 s).thinVerts ⊆ Xbase ∧ (P2 s).thinVerts ⊆ Xbase)
    (hP_thin_disj12 : ∀ s t, Disjoint (P1 s).thinVerts (P2 t).thinVerts)
    (hP_thin_disj11 : ∀ s t, s ≠ t → Disjoint (P1 s).thinVerts (P1 t).thinVerts)
    (hP_thin_disj22 : ∀ s t, s ≠ t → Disjoint (P2 s).thinVerts (P2 t).thinVerts)
    (hP_res_no_T : ∀ s (j : Fin 5),
      (P1 s).resIdx j ≠ idxT ∧ (P1 s).resIdx j ≠ idxT' ∧
      (P2 s).resIdx j ≠ idxT ∧ (P2 s).resIdx j ≠ idxT')
    (hP_res_disj12 : ∀ s t (i j : Fin 5), (P1 s).resIdx i ≠ (P2 t).resIdx j)
    (hP_res_disj11 : ∀ s t, s ≠ t → ∀ i j : Fin 5, (P1 s).resIdx i ≠ (P1 t).resIdx j)
    (hP_res_disj22 : ∀ s t, s ≠ t → ∀ i j : Fin 5, (P2 s).resIdx i ≠ (P2 t).resIdx j)
    (hP_res_disj_aux : ∀ s a (j : Fin 5), (P1 s).resIdx j ≠ aux a ∧ (P2 s).resIdx j ≠ aux a)
    (hXbase_room : (Xbase.card : ℝ) + (3 * (D W.card) ^ 3 : ℝ) * (2 * (H W.card + 1) + 2) ≤ (L W.card : ℝ) ^ 40) :
    ∃ (xStart yEnd : V) (_ : xStart ∈ (RS.res idxT).verts) (_ : yEnd ∈ (RS.res idxT').verts)
      (baseLen : ℕ) (connVerts : Finset V)
      (pathOf : ∀ k ≤ 100 * D W.card, (subG G W).Walk xStart yEnd),
      p / 2 - 30 * D W.card ≤ baseLen ∧
      baseLen ≤ p / 2 - 26 * D W.card ∧
      connVerts.card ≤ 3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) ∧
      Disjoint connVerts Xbase ∧
      Disjoint connVerts RS.allVerts ∧
      (∀ k (hk : k ≤ 100 * D W.card), (pathOf k hk).IsPath) ∧
      (∀ k (hk : k ≤ 100 * D W.card), (pathOf k hk).length = baseLen + 2 * k) ∧
      (∀ k (hk : k ≤ 100 * D W.card), ∀ w ∈ (pathOf k hk).support, w ≠ xStart → w ≠ yEnd →
        w ∈ connVerts ∪
          (Finset.univ.biUnion (fun s => (P1 s).thinVerts ∪ (P2 s).thinVerts)) ∪
          (Finset.univ.biUnion (fun s => Finset.univ.biUnion (fun j : Fin 5 =>
            (RS.res ((P1 s).resIdx j)).verts ∪ (RS.res ((P2 s).resIdx j)).verts))) ∪
          (Finset.univ.biUnion (fun a => (RS.res (aux a)).verts))) := by
  -- Step 1: start with a single connector from `idxT` to `aux 0` (`maxFlips = 0`, `baseLen ≤ 2D`),
  -- wait: we have `2 * D^3` aux reservoirs (`aux 0` starts, `aux 1 .. aux (2D^3 - 1)` step,
  -- total `2D^3 - 1` steps which is STILL `≥ 2 * D^3 - 1 > p/2 - 30D`? Wait: `p ≤ 4 D^3` so `p/2 - 30D ≤ 2 D^3 - 30D`!!
  -- YES!! Starting at `aux 0` leaves `2 D^3 - 1 > 2 D^3 - 30 D` auxiliary steps!!)
  have hD_pos : 1 ≤ D W.card := by
    unfold D
    have hL : 0 < L W.card := by have := hOk.L_ge; omega
    exact pow_pos hL 5
  have h2D3_gt : 30 * D W.card < 2 * (D W.card) ^ 3 := by have := hOk.D_cubed_ge; omega
  have hXbase_le : (Xbase.card : ℝ) ≤ (L W.card : ℝ) ^ 40 := by
    have : (0 : ℝ) ≤ (3 * (D W.card) ^ 3 : ℝ) * (2 * (H W.card + 1) + 2) := by positivity
    linarith
  let a0 : Fin (2 * (D W.card) ^ 3) := ⟨0, by omega⟩
  obtain ⟨x0, hx0, v0, hv0, c0, hc0_p, hc0_ge1, hc0_le, hc0_i⟩ :=
    connection_rule G hW hOk RS (haux_no_T a0).1.symm hXbase_le
  let c0Thin : Finset V := c0.support.toFinset \ RS.allVerts
  have hc0Thin_card : c0Thin.card ≤ 2 * (H W.card + 1) + 2 := by
    have h1 : c0Thin.card ≤ c0.support.toFinset.card := Finset.card_le_card Finset.sdiff_subset
    have h2 := walk_support_toFinset_card_le c0
    omega
  have hc0Thin_disjX : Disjoint c0Thin Xbase := by
    rw [Finset.disjoint_left]; intro z hz hzX
    rcases Finset.mem_sdiff.mp hz with ⟨hzc, hnr⟩
    have hzx : z ≠ x0 := fun h => hnr (Finset.mem_biUnion.mpr ⟨idxT, Finset.mem_univ _, h ▸ hx0⟩)
    have hzv : z ≠ v0 := fun h => hnr (Finset.mem_biUnion.mpr ⟨aux a0, Finset.mem_univ _, h ▸ hv0⟩)
    exact (hc0_i z (List.mem_toFinset.mp hzc) hzx hzv).1 hzX
  let rp0 : RoutePrefix G W RS idxT := {
    xStart := x0
    hxStart := hx0
    curIdx := aux a0
    hcur_ne_T := (haux_no_T a0).1
    curPt := v0
    hcurPt := hv0
    maxFlips := 0
    baseLen := c0.length
    usedThin := c0Thin
    usedRes := ∅
    usedThin_disj_res := disjoint_sdiff_self_left
    hT_not_used := by simp
    hcur_not_used := by simp
    pathOf := fun _ _ => c0
    pathOf_isPath := fun _ _ => hc0_p
    pathOf_len := fun k hk => by
      have hk0 : k = 0 := by omega
      subst hk0; simp
    pathOf_int := by
      intro _ _ w hw hwx hwv
      exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨List.mem_toFinset.mpr hw, (hc0_i w hw hwx hwv).2⟩)
  }
  -- Step 2: inductively append all `m ≤ 100 * D W.card` switch pairs `(P1 s, P2 s)`!
  have hpairs : ∀ m ≤ 100 * D W.card,
      ∃ (rp : RoutePrefix G W RS idxT) (cAll : Finset V),
        rp.maxFlips = m ∧
        rp.baseLen ≤ 2 * D W.card + m * (8 * D W.card) ∧
        cAll.card ≤ (1 + 2 * m) * (2 * (H W.card + 1) + 2) ∧
        Disjoint cAll Xbase ∧
        Disjoint cAll RS.allVerts ∧
        rp.usedThin ⊆ cAll ∪ (Finset.univ.filter (fun s : Fin (100 * D W.card) => s.1 < m)).biUnion
          (fun s => (P1 s).thinVerts ∪ (P2 s).thinVerts) ∧
        (∀ r ∈ insert rp.curIdx rp.usedRes,
          r = aux a0 ∨ ∃ s : Fin (100 * D W.card), s.1 < m ∧
            ∃ j : Fin 5, r = (P1 s).resIdx j ∨ r = (P2 s).resIdx j) := by
    intro m
    induction m with
    | zero =>
        intro _
        refine ⟨rp0, c0Thin, rfl,
          by have := hOk.step_le_2D; simp only [rp0]; omega,
          by simpa using hc0Thin_card, hc0Thin_disjX, disjoint_sdiff_self_left,
          Finset.subset_union_left, ?_⟩
        intro r hr; simp only [rp0, Finset.mem_insert, Finset.notMem_empty, or_false] at hr
        exact Or.inl hr
    | succ k ih =>
        intro hk
        rcases ih (by omega) with ⟨rp, cAll, hfl, hbl, hcAll_card, hcAll_disjX, hcAll_disjR, hth_sub, hres_sub⟩
        let s : Fin (100 * D W.card) := ⟨k, by omega⟩
        let Xf := Xbase ∪ cAll
        have hXf_room : (Xf.card : ℝ) + (2 * (H W.card + 1) + 2) ≤ (L W.card : ℝ) ^ 40 := by
          have h1 : Xf.card + (2 * (H W.card + 1) + 2) ≤
              Xbase.card + (2 + 2 * k) * (2 * (H W.card + 1) + 2) := by
            have hu : Xf.card ≤ Xbase.card + cAll.card := Finset.card_union_le Xbase cAll
            have hlin : (1 + 2 * k) * (2 * (H W.card + 1) + 2) + (2 * (H W.card + 1) + 2) =
                (2 + 2 * k) * (2 * (H W.card + 1) + 2) := by ring
            omega
          have h2 : 2 + 2 * k ≤ 3 * (D W.card) ^ 3 := by
            have := hOk.D_cubed_ge
            have hD100 : 100 * D W.card ≤ (D W.card) ^ 3 := by
              have hDge : 100 ≤ D W.card := by
                unfold D; have := hOk.L_ge
                calc 100 ≤ 100 ^ 5 := by decide
                  _ ≤ (L W.card) ^ 5 := Nat.pow_le_pow_left (by omega) 5
              calc 100 * D W.card ≤ D W.card * D W.card := Nat.mul_le_mul_right _ hDge
                _ ≤ D W.card * D W.card * D W.card := Nat.le_mul_of_pos_right _ hD_pos
                _ = (D W.card) ^ 3 := by ring
            omega
          have h3 : Xbase.card + (2 + 2 * k) * (2 * (H W.card + 1) + 2) ≤
              Xbase.card + 3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) :=
            Nat.add_le_add_left (Nat.mul_le_mul_right _ h2) _
          have h4R : (Xf.card : ℝ) + (2 * (H W.card + 1) + 2) ≤
              (Xbase.card : ℝ) + (3 * (D W.card) ^ 3 : ℝ) * (2 * (H W.card + 1) + 2) := by
            exact_mod_cast le_trans h1 h3
          linarith only [h4R, hXbase_room]
        have hrp_in_Xf : rp.usedThin ⊆ Xf := by
          intro z hz
          rcases Finset.mem_union.mp (hth_sub hz) with hc | hp
          · exact Finset.mem_union_right _ hc
          · rcases Finset.mem_biUnion.mp hp with ⟨t, _, hzt⟩
            rcases Finset.mem_union.mp hzt with h1 | h2
            · exact Finset.mem_union_left _ ((hP_thin_in t).1 h1)
            · exact Finset.mem_union_left _ ((hP_thin_in t).2 h2)
        have hP1_disj_rp : Disjoint (P1 s).thinVerts rp.usedThin := by
          apply Disjoint.mono_right hth_sub
          rw [Finset.disjoint_union_right]
          refine ⟨(Disjoint.mono_right (hP_thin_in s).1 hcAll_disjX).symm, ?_⟩
          rw [Finset.disjoint_right]; intro z hz
          rcases Finset.mem_biUnion.mp hz with ⟨t, ht, hzt⟩
          have hst : s ≠ t := fun h => by
            have := (Finset.mem_filter.mp ht).2; subst h; simp [s] at this
          rcases Finset.mem_union.mp hzt with h1 | h2
          · exact Finset.disjoint_right.mp (hP_thin_disj11 s t hst) h1
          · exact Finset.disjoint_right.mp (hP_thin_disj12 s t) h2
        have hP2_disj_rp : Disjoint (P2 s).thinVerts rp.usedThin := by
          apply Disjoint.mono_right hth_sub
          rw [Finset.disjoint_union_right]
          refine ⟨(Disjoint.mono_right (hP_thin_in s).2 hcAll_disjX).symm, ?_⟩
          rw [Finset.disjoint_right]; intro z hz
          rcases Finset.mem_biUnion.mp hz with ⟨t, ht, hzt⟩
          have hst : s ≠ t := fun h => by
            have := (Finset.mem_filter.mp ht).2; subst h; simp [s] at this
          rcases Finset.mem_union.mp hzt with h1 | h2
          · exact Finset.disjoint_left.mp (hP_thin_disj12 t s) h1
          · exact Finset.disjoint_right.mp (hP_thin_disj22 s t hst) h2
        have hP1_fresh : ∀ j : Fin 5, (P1 s).resIdx j ≠ idxT ∧ (P1 s).resIdx j ≠ rp.curIdx ∧
            (P1 s).resIdx j ∉ rp.usedRes := by
          intro j
          refine ⟨(hP_res_no_T s j).1, ?_, ?_⟩
          · intro heq
            rcases hres_sub rp.curIdx (Finset.mem_insert_self _ _) with h0 | ⟨t, ht, j', h1 | h2⟩
            · exact (hP_res_disj_aux s a0 j).1 (heq.trans h0)
            · exact hP_res_disj11 s t (fun h => by subst h; simp [s] at ht) j j' (heq.trans h1)
            · exact hP_res_disj12 s t j j' (heq.trans h2)
          · intro hm
            rcases hres_sub _ (Finset.mem_insert_of_mem hm) with h0 | ⟨t, ht, j', h1 | h2⟩
            · exact (hP_res_disj_aux s a0 j).1 h0
            · exact hP_res_disj11 s t (fun h => by subst h; simp [s] at ht) j j' h1
            · exact hP_res_disj12 s t j j' h2
        have hP2_fresh : ∀ j : Fin 5, (P2 s).resIdx j ≠ idxT ∧ (P2 s).resIdx j ≠ rp.curIdx ∧
            (P2 s).resIdx j ∉ rp.usedRes := by
          intro j
          refine ⟨(hP_res_no_T s j).2.2.1, ?_, ?_⟩
          · intro heq
            rcases hres_sub rp.curIdx (Finset.mem_insert_self _ _) with h0 | ⟨t, ht, j', h1 | h2⟩
            · exact (hP_res_disj_aux s a0 j).2 (heq.trans h0)
            · exact (hP_res_disj12 t s j' j).symm (heq.trans h1)
            · exact hP_res_disj22 s t (fun h => by subst h; simp [s] at ht) j j' (heq.trans h2)
          · intro hm
            rcases hres_sub _ (Finset.mem_insert_of_mem hm) with h0 | ⟨t, ht, j', h1 | h2⟩
            · exact (hP_res_disj_aux s a0 j).2 h0
            · exact (hP_res_disj12 t s j' j).symm h1
            · exact hP_res_disj22 s t (fun h => by subst h; simp [s] at ht) j j' h2
        obtain ⟨rp', cNew, hcur', hfl', hbl', hcNew_card, hcNew_disjXf, hcNew_disjR, hth', hres'⟩ :=
          routePrefix_append_pair G hW hOk RS rp (P1 s) (P2 s)
            ((hcyc1 s).trans (hcyc2 s).symm) hXf_room hrp_in_Xf
            (Finset.Subset.trans (hP_thin_in s).1 Finset.subset_union_left)
            (Finset.Subset.trans (hP_thin_in s).2 Finset.subset_union_left)
            hP1_disj_rp hP2_disj_rp (hP_thin_disj12 s s)
            hP1_fresh hP2_fresh (hP_res_disj12 s s)
        refine ⟨rp', cAll ∪ cNew, (by omega),
          (by have hmul : (k + 1) * (8 * D W.card) = k * (8 * D W.card) + 8 * D W.card := by ring
              omega),
          (by have hu := Finset.card_union_le cAll cNew
              have hmul : (1 + 2 * (k + 1)) * (2 * (H W.card + 1) + 2) =
                  (1 + 2 * k) * (2 * (H W.card + 1) + 2) + 2 * (2 * (H W.card + 1) + 2) := by ring
              omega),
          Finset.disjoint_union_left.mpr ⟨hcAll_disjX,
            Disjoint.mono_right Finset.subset_union_left hcNew_disjXf⟩,
          Finset.disjoint_union_left.mpr ⟨hcAll_disjR, hcNew_disjR⟩, ?_, ?_⟩
        · intro z hz
          rw [hth'] at hz
          simp only [Finset.mem_union] at hz
          rcases hz with ((hzr | hz1) | hz2) | hzc
          · rcases Finset.mem_union.mp (hth_sub hzr) with hc | hp
            · exact Finset.mem_union_left _ (Finset.mem_union_left _ hc)
            · rcases Finset.mem_biUnion.mp hp with ⟨t, ht, hzt⟩
              have ht' : t ∈ Finset.univ.filter (fun s' : Fin (100 * D W.card) => s'.1 < k + 1) := by
                simp only [Finset.mem_filter, Finset.mem_univ, true_and] at ht ⊢; omega
              exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨t, ht', hzt⟩)
          · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
              ⟨s, by simp [s], Finset.mem_union_left _ hz1⟩)
          · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr
              ⟨s, by simp [s], Finset.mem_union_right _ hz2⟩)
          · exact Finset.mem_union_left _ (Finset.mem_union_right _ hzc)
        · intro r hr
          rw [Finset.mem_insert, hcur', hres'] at hr
          rcases hr with rfl | hmem
          · exact Or.inr ⟨s, by simp [s], 4, Or.inr rfl⟩
          · rcases Finset.mem_union.mp hmem with hold | hnew
            · rcases hres_sub r (Finset.mem_insert_of_mem hold) with h0 | ⟨t, ht, j', hj'⟩
              · exact Or.inl h0
              · exact Or.inr ⟨t, by omega, j', hj'⟩
            · simp only [Finset.mem_insert, Finset.mem_singleton] at hnew
              rcases hnew with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
              · rcases hres_sub rp.curIdx (Finset.mem_insert_self _ _) with h0 | ⟨t, ht, j', hj'⟩
                · exact Or.inl h0
                · exact Or.inr ⟨t, by omega, j', hj'⟩
              · exact Or.inr ⟨s, by simp [s], 0, Or.inl rfl⟩
              · exact Or.inr ⟨s, by simp [s], 1, Or.inl rfl⟩
              · exact Or.inr ⟨s, by simp [s], 3, Or.inl rfl⟩
              · exact Or.inr ⟨s, by simp [s], 4, Or.inl rfl⟩
              · exact Or.inr ⟨s, by simp [s], 0, Or.inr rfl⟩
              · exact Or.inr ⟨s, by simp [s], 2, Or.inr rfl⟩
              · exact Or.inr ⟨s, by simp [s], 3, Or.inr rfl⟩
  obtain ⟨rpP, cP, hflP, hblP, hcP_card, hcP_disjX, hcP_disjR, hthP_sub, hresP_sub⟩ :=
    hpairs (100 * D W.card) (le_refl _)
  -- Verify `rpP.baseLen < p / 2 - 30 * D W.card`:
  have hblP_lt : rpP.baseLen < p / 2 - 30 * D W.card := by
    have h1 := hOk.base_route_short
    have h2 : 2 * D W.card + 100 * D W.card * (8 * D W.card) =
        200 * D W.card * (4 * D W.card) + 2 * D W.card := by ring
    omega
  -- Step 3: step through fresh auxiliary reservoirs `aux 1, aux 2, ...` until `baseLen ≥ p / 2 - 30 * D`:
  let target := p / 2 - 30 * D W.card
  have hsteps : ∀ m ≤ 2 * (D W.card) ^ 3 - 1,
      ∃ (rp : RoutePrefix G W RS idxT) (cAll : Finset V),
        rp.maxFlips = 100 * D W.card ∧
        (target ≤ rp.baseLen ∧ rp.baseLen ≤ target + 2 * D W.card ∨
          (rp.baseLen < target ∧ rpP.baseLen + m ≤ rp.baseLen)) ∧
        cAll.card ≤ (1 + 200 * D W.card + m) * (2 * (H W.card + 1) + 2) ∧
        Disjoint cAll Xbase ∧
        Disjoint cAll RS.allVerts ∧
        rp.usedThin ⊆ cAll ∪ Finset.univ.biUnion (fun s => (P1 s).thinVerts ∪ (P2 s).thinVerts) ∧
        (∀ r ∈ insert rp.curIdx rp.usedRes,
          (∃ a : Fin (2 * (D W.card) ^ 3), a.1 ≤ m ∧ r = aux a) ∨
          (∃ s : Fin (100 * D W.card), ∃ j : Fin 5, r = (P1 s).resIdx j ∨ r = (P2 s).resIdx j)) := by
    intro m
    induction m with
    | zero =>
        intro _
        refine ⟨rpP, cP, hflP, Or.inr ⟨hblP_lt, by omega⟩,
          (by have heq : 1 + 200 * D W.card + 0 = 1 + 2 * (100 * D W.card) := by ring
              rw [heq]; exact hcP_card),
          hcP_disjX, hcP_disjR,
          Finset.Subset.trans hthP_sub (Finset.union_subset_union_right
            (Finset.biUnion_subset_biUnion_of_subset_left _ (Finset.filter_subset _ _))),
          ?_⟩
        intro r hr
        rcases hresP_sub r hr with h0 | ⟨s, _, j, hj⟩
        · exact Or.inl ⟨a0, le_refl 0, h0⟩
        · exact Or.inr ⟨s, j, hj⟩
    | succ k ih =>
        intro hk
        rcases ih (by omega) with ⟨rp, cAll, hfl, hprog, hcAll_card, hcAll_disjX, hcAll_disjR, hth_sub, hres_sub⟩
        rcases hprog with ⟨hlo, hhi⟩ | ⟨hlt, hinc⟩
        · -- Already reached `[target, target + 2D]`, stay put!
          refine ⟨rp, cAll, hfl, Or.inl ⟨hlo, hhi⟩,
            le_trans hcAll_card (Nat.mul_le_mul_right _ (by omega)),
            hcAll_disjX, hcAll_disjR, hth_sub, ?_⟩
          intro r hr
          rcases hres_sub r hr with ⟨a, ha, rfl⟩ | h2
          · exact Or.inl ⟨a, by omega, rfl⟩
          · exact Or.inr h2
        · -- Take one step to `aux ⟨k + 1, ...⟩`!
          let aNext : Fin (2 * (D W.card) ^ 3) := ⟨k + 1, by omega⟩
          let Xf := Xbase ∪ cAll
          have hXf_le : (Xf.card : ℝ) ≤ (L W.card : ℝ) ^ 40 := by
            have h1 : 1 + 200 * D W.card + k ≤ 3 * (D W.card) ^ 3 := by
              have hDge : 100 ≤ D W.card := by
                unfold D; have := hOk.L_ge
                calc 100 ≤ 100 ^ 5 := by decide
                  _ ≤ (L W.card) ^ 5 := Nat.pow_le_pow_left (by omega) 5
              have h200 : 200 * D W.card + 2 ≤ (D W.card) ^ 3 := by
                have h3 : 201 * D W.card ≤ (D W.card) ^ 3 := by
                  have hD2 : 201 ≤ D W.card * D W.card := by
                    calc 201 ≤ 100 * 100 := by decide
                      _ ≤ D W.card * D W.card := Nat.mul_le_mul hDge hDge
                  calc 201 * D W.card ≤ (D W.card * D W.card) * D W.card := Nat.mul_le_mul_right _ hD2
                    _ = (D W.card) ^ 3 := by ring
                omega
              omega
            have h2 : Xf.card ≤ Xbase.card + 3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) :=
              le_trans (Finset.card_union_le _ _)
                (Nat.add_le_add_left (le_trans hcAll_card (Nat.mul_le_mul_right _ h1)) _)
            have h2R : (Xf.card : ℝ) ≤
                (Xbase.card : ℝ) + (3 * (D W.card) ^ 3 : ℝ) * (2 * (H W.card + 1) + 2) := by
              exact_mod_cast h2
            linarith only [h2R, hXbase_room]
          have hrp_in_Xf : rp.usedThin ⊆ Xf := by
            intro z hz
            rcases Finset.mem_union.mp (hth_sub hz) with hc | hp
            · exact Finset.mem_union_right _ hc
            · rcases Finset.mem_biUnion.mp hp with ⟨s, _, hzs⟩
              rcases Finset.mem_union.mp hzs with h1 | h2
              · exact Finset.mem_union_left _ ((hP_thin_in s).1 h1)
              · exact Finset.mem_union_left _ ((hP_thin_in s).2 h2)
          have ha_fresh : aux aNext ≠ rp.curIdx ∧ aux aNext ∉ rp.usedRes := by
            constructor
            · intro heq
              rcases hres_sub rp.curIdx (Finset.mem_insert_self _ _) with ⟨a, ha, h1⟩ | ⟨s, j, h1 | h2⟩
              · have := congrArg Fin.val (haux_inj (heq.trans h1)); simp [aNext] at this; omega
              · exact (hP_res_disj_aux s aNext j).1 (heq.trans h1).symm
              · exact (hP_res_disj_aux s aNext j).2 (heq.trans h2).symm
            · intro hm
              rcases hres_sub _ (Finset.mem_insert_of_mem hm) with ⟨a, ha, h1⟩ | ⟨s, j, h1 | h2⟩
              · have := congrArg Fin.val (haux_inj h1); simp [aNext] at this; omega
              · exact (hP_res_disj_aux s aNext j).1 h1.symm
              · exact (hP_res_disj_aux s aNext j).2 h2.symm
          obtain ⟨rp', cNew, hcur', hfl', hbl_ge, hbl_le, hcNew_card, hcNew_disjXf, hcNew_disjR, hth', hres'⟩ :=
            routePrefix_step G hW hOk RS rp hXf_le hrp_in_Xf (aux aNext)
              ha_fresh.1 (haux_no_T aNext).1 ha_fresh.2
          refine ⟨rp', cAll ∪ cNew, (by omega), ?_,
            (by have hu := Finset.card_union_le cAll cNew
                have hm : (1 + 200 * D W.card + (k + 1)) * (2 * (H W.card + 1) + 2) =
                    (1 + 200 * D W.card + k) * (2 * (H W.card + 1) + 2) + (2 * (H W.card + 1) + 2) := by ring
                omega),
            Finset.disjoint_union_left.mpr ⟨hcAll_disjX,
              Disjoint.mono_right Finset.subset_union_left hcNew_disjXf⟩,
            Finset.disjoint_union_left.mpr ⟨hcAll_disjR, hcNew_disjR⟩, ?_, ?_⟩
          · by_cases hreached : target ≤ rp'.baseLen
            · exact Or.inl ⟨hreached, by omega⟩
            · exact Or.inr ⟨by omega, by omega⟩
          · intro z hz; rw [hth', Finset.mem_union] at hz
            rcases hz with hzr | hzc
            · rcases Finset.mem_union.mp (hth_sub hzr) with hc | hp
              · exact Finset.mem_union_left _ (Finset.mem_union_left _ hc)
              · exact Finset.mem_union_right _ hp
            · exact Finset.mem_union_left _ (Finset.mem_union_right _ hzc)
          · intro r hr; rw [Finset.mem_insert, hcur', hres'] at hr
            rcases hr with rfl | hmem
            · exact Or.inl ⟨aNext, le_refl _, rfl⟩
            · rcases hres_sub r hmem with ⟨a, ha, rfl⟩ | h2
              · exact Or.inl ⟨a, by omega, rfl⟩
              · exact Or.inr h2
  obtain ⟨rpMid, cMid, hflMid, hprogMid, hcMid_card, hcMid_disjX, hcMid_disjR, hthMid_sub, hresMid_sub⟩ :=
    hsteps (2 * (D W.card) ^ 3 - 1) (le_refl _)
  have hMid_band : target ≤ rpMid.baseLen ∧ rpMid.baseLen ≤ target + 2 * D W.card := by
    rcases hprogMid with hgood | ⟨hlt, hinc⟩
    · exact hgood
    · exfalso; omega
  -- Step 4: final step from `rpMid.curIdx` into `idxT'`!
  let Xf := Xbase ∪ cMid
  have hXf_le : (Xf.card : ℝ) ≤ (L W.card : ℝ) ^ 40 := by
    have h1 : 1 + 200 * D W.card + (2 * (D W.card) ^ 3 - 1) ≤ 3 * (D W.card) ^ 3 := by
      have hDge : 100 ≤ D W.card := by
        unfold D; have := hOk.L_ge
        calc 100 ≤ 100 ^ 5 := by decide
          _ ≤ (L W.card) ^ 5 := Nat.pow_le_pow_left (by omega) 5
      have h200 : 200 * D W.card ≤ (D W.card) ^ 3 := by
        have hD2 : 200 ≤ D W.card * D W.card := by
          calc 200 ≤ 100 * 100 := by decide
            _ ≤ D W.card * D W.card := Nat.mul_le_mul hDge hDge
        calc 200 * D W.card ≤ (D W.card * D W.card) * D W.card := Nat.mul_le_mul_right _ hD2
          _ = (D W.card) ^ 3 := by ring
      omega
    have h2 : Xf.card ≤ Xbase.card + 3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) :=
      le_trans (Finset.card_union_le _ _)
        (Nat.add_le_add_left (le_trans hcMid_card (Nat.mul_le_mul_right _ h1)) _)
    have h2R : (Xf.card : ℝ) ≤
        (Xbase.card : ℝ) + (3 * (D W.card) ^ 3 : ℝ) * (2 * (H W.card + 1) + 2) := by
      exact_mod_cast h2
    linarith only [h2R, hXbase_room]
  have hrpMid_in_Xf : rpMid.usedThin ⊆ Xf := by
    intro z hz
    rcases Finset.mem_union.mp (hthMid_sub hz) with hc | hp
    · exact Finset.mem_union_right _ hc
    · rcases Finset.mem_biUnion.mp hp with ⟨s, _, hzs⟩
      rcases Finset.mem_union.mp hzs with h1 | h2
      · exact Finset.mem_union_left _ ((hP_thin_in s).1 h1)
      · exact Finset.mem_union_left _ ((hP_thin_in s).2 h2)
  have hT'_fresh : idxT' ≠ rpMid.curIdx ∧ idxT' ∉ rpMid.usedRes := by
    have hnot : ∀ r ∈ insert rpMid.curIdx rpMid.usedRes, r ≠ idxT' := by
      intro r hr
      rcases hresMid_sub r hr with ⟨a, _, rfl⟩ | ⟨s, j, rfl | rfl⟩
      · exact (haux_no_T a).2
      · exact (hP_res_no_T s j).2.1
      · exact (hP_res_no_T s j).2.2.2
    exact ⟨(hnot _ (Finset.mem_insert_self _ _)).symm, fun h => hnot _ (Finset.mem_insert_of_mem h) rfl⟩
  obtain ⟨rpFin, cFin, hcurFin, hflFin, hblFin_ge, hblFin_le, hcFin_card, hcFin_disjXf, hcFin_disjR,
    hthFin, hresFin⟩ :=
    routePrefix_step G hW hOk RS rpMid hXf_le hrpMid_in_Xf idxT' hT'_fresh.1 hTT'.symm hT'_fresh.2
  have hcTot_card : (cMid ∪ cFin).card ≤ 3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) := by
    have h1 : 1 + 200 * D W.card + (2 * (D W.card) ^ 3 - 1) + 1 ≤ 3 * (D W.card) ^ 3 := by
      have hDge : 100 ≤ D W.card := by
        unfold D; have := hOk.L_ge
        calc 100 ≤ 100 ^ 5 := by decide
          _ ≤ (L W.card) ^ 5 := Nat.pow_le_pow_left (by omega) 5
      have h200 : 200 * D W.card + 1 ≤ (D W.card) ^ 3 := by
        have hD2 : 201 ≤ D W.card * D W.card := by
          calc 201 ≤ 100 * 100 := by decide
            _ ≤ D W.card * D W.card := Nat.mul_le_mul hDge hDge
        calc 200 * D W.card + 1 ≤ 201 * D W.card := by omega
          _ ≤ (D W.card * D W.card) * D W.card := Nat.mul_le_mul_right _ hD2
          _ = (D W.card) ^ 3 := by ring
      omega
    have hu := Finset.card_union_le cMid cFin
    have hsum : (1 + 200 * D W.card + (2 * (D W.card) ^ 3 - 1)) * (2 * (H W.card + 1) + 2) +
        (2 * (H W.card + 1) + 2) =
        (1 + 200 * D W.card + (2 * (D W.card) ^ 3 - 1) + 1) * (2 * (H W.card + 1) + 2) := by ring
    exact le_trans hu (le_trans (by omega) (Nat.mul_le_mul_right _ h1))
  refine ⟨rpFin.xStart, rpFin.curPt, rpFin.hxStart, hcurFin ▸ rpFin.hcurPt,
    rpFin.baseLen, cMid ∪ cFin, fun k hk => rpFin.pathOf k (hflFin ▸ (hflMid ▸ hk)),
    by omega, by omega, hcTot_card,
    Finset.disjoint_union_left.mpr ⟨hcMid_disjX, Disjoint.mono_right Finset.subset_union_left hcFin_disjXf⟩,
    Finset.disjoint_union_left.mpr ⟨hcMid_disjR, hcFin_disjR⟩,
    fun k hk => rpFin.pathOf_isPath k _,
    fun k hk => rpFin.pathOf_len k _, ?_⟩
  intro k hk w hw hwx hwy
  rcases Finset.mem_union.mp (rpFin.pathOf_int k _ w hw hwx hwy) with hth | hres
  · rw [hthFin, Finset.mem_union] at hth
    rcases hth with h1 | h2
    · rcases Finset.mem_union.mp (hthMid_sub h1) with hc | hp
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ hc)))
      · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ hp))
    · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ h2)))
  · rcases Finset.mem_biUnion.mp hres with ⟨r, hr, hwr⟩
    rw [hresFin] at hr
    rcases hresMid_sub r hr with ⟨a, _, rfl⟩ | ⟨s, j, rfl | rfl⟩
    · exact Finset.mem_union_right _ (Finset.mem_biUnion.mpr ⟨a, Finset.mem_univ _, hwr⟩)
    · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_biUnion.mpr
        ⟨s, Finset.mem_univ _, Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, Finset.mem_union_left _ hwr⟩⟩))
    · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_biUnion.mpr
        ⟨s, Finset.mem_univ _, Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, Finset.mem_union_right _ hwr⟩⟩))

/-- **Core Even-Cycle Interval Theorem (`girth.md` §6, `expansion.md` §5)**:
    For any minimal core `W` with `ParamsOk W.card` and girth `≥ 487`, `subG G W` contains a
    simple cycle of **every even length** `p ∈ [2 * (D W.card)^3, 4 * (D W.card)^3]`. -/
theorem core_even_cycles (G : SimpleGraph V) {W : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hbuild : ∀ (RS : ReservoirSystem G W) (X : Finset V),
      (X.card : ℝ) + (3 * (D W.card : ℝ) + 100) ≤ (L W.card : ℝ)^40 →
      ∀ tgt : Fin 5 → Fin (tRes W.card), Function.Injective tgt →
      ∃ P : Piece G W RS, Disjoint P.thinVerts X ∧ (∀ i : Fin 5, ∃ j : Fin 5, P.resIdx i = tgt j)) :
    ∀ p : ℕ, Even p → 2 * (D W.card) ^ 3 ≤ p → p ≤ 4 * (D W.card) ^ 3 →
      HasSimpleCycleOfLen (subG G W) p := by
  obtain ⟨RS⟩ := exists_reservoirSystem G hW hOk
  -- Pre-allocate `5 * L^20` reservoirs for `L^20` pieces, 2 terminal reservoirs `idxT, idxT'`,
  -- and `3 * (2 * D^3)` auxiliary reservoirs (all `< tRes W.card` by `hOk.res_count_ok`!):
  have hres_ok := hOk.res_count_ok
  let idxT : Fin (tRes W.card) := ⟨5 * (L W.card) ^ 20, by omega⟩
  let idxT' : Fin (tRes W.card) := ⟨5 * (L W.card) ^ 20 + 1, by omega⟩
  have hTT' : idxT ≠ idxT' := fun h => by have := congrArg Fin.val h; simp [idxT, idxT'] at this
  let pieceTgt : ∀ k < (L W.card) ^ 20, Fin 5 → Fin (tRes W.card) :=
    fun k hk j => ⟨5 * k + j.1, by omega⟩
  -- Sequentially build `L^20` pairwise disjoint pieces!
  have hbuild_all : ∀ m ≤ (L W.card) ^ 20,
      ∃ pieces : Fin m → Piece G W RS,
        (∀ a b : Fin m, a ≠ b → Disjoint (pieces a).thinVerts (pieces b).thinVerts) ∧
        (∀ (a : Fin m) (j : Fin 5), ((pieces a).resIdx j).1 / 5 = a.1 ∧
          ((pieces a).resIdx j).1 < 5 * (L W.card) ^ 20) := by
    intro m
    induction m with
    | zero => exact fun _ => ⟨fun a => Fin.elim0 a, fun a => Fin.elim0 a, fun a => Fin.elim0 a⟩
    | succ k ih =>
        intro hk
        rcases ih (by omega) with ⟨pieces, hdisj, hres_rng⟩
        let Xk : Finset V := Finset.univ.biUnion (fun a : Fin k => (pieces a).thinVerts)
        have hXk_card : Xk.card ≤ k * (3 * D W.card + 100) := by
          calc Xk.card ≤ ∑ a : Fin k, (pieces a).thinVerts.card := Finset.card_biUnion_le
            _ ≤ ∑ _a : Fin k, (3 * D W.card + 100) := Finset.sum_le_sum (fun a _ => (pieces a).thinVerts_card)
            _ = k * (3 * D W.card + 100) := by simp
        have hXk_room : (Xk.card : ℝ) + (3 * (D W.card : ℝ) + 100) ≤ (L W.card : ℝ) ^ 40 := by
          have h1 : Xk.card + (3 * D W.card + 100) ≤ (k + 1) * (3 * D W.card + 100) := by
            have : (k + 1) * (3 * D W.card + 100) = k * (3 * D W.card + 100) + (3 * D W.card + 100) := by ring
            omega
          have h2 : (k + 1) * (3 * D W.card + 100) ≤ (L W.card) ^ 20 * (3 * D W.card + 100) :=
            Nat.mul_le_mul_right _ hk
          have h3 : Xk.card + (3 * D W.card + 100) ≤ (L W.card) ^ 40 :=
            le_trans (le_trans h1 h2) (le_trans (Nat.le_add_right _ _) hOk.thin_excl_ok)
          exact_mod_cast h3
        let tgt : Fin 5 → Fin (tRes W.card) := pieceTgt k (by omega)
        have htgt_inj : Function.Injective tgt := by
          intro i j hij; apply Fin.ext
          have := congrArg Fin.val hij; simp [tgt, pieceTgt] at this; omega
        obtain ⟨Pnew, hPnew_disjX, hPnew_res⟩ := hbuild RS Xk hXk_room tgt htgt_inj
        let pieces' : Fin (k + 1) → Piece G W RS :=
          fun a => if h : a.1 < k then pieces ⟨a.1, h⟩ else Pnew
        refine ⟨pieces', ?_, ?_⟩
        · intro a b hab
          by_cases ha : a.1 < k <;> by_cases hb : b.1 < k
          · simp only [pieces', ha, hb, ↓reduceDIte]
            exact hdisj ⟨a.1, ha⟩ ⟨b.1, hb⟩ (fun h => hab (Fin.ext (by simpa using congrArg Fin.val h)))
          · simp only [pieces', ha, hb, ↓reduceDIte]
            exact (Disjoint.mono_right (Finset.subset_biUnion_of_mem
              (fun x : Fin k => (pieces x).thinVerts) (Finset.mem_univ (⟨a.1, ha⟩ : Fin k))) hPnew_disjX).symm
          · simp only [pieces', ha, hb, ↓reduceDIte]
            exact Disjoint.mono_right (Finset.subset_biUnion_of_mem
              (fun x : Fin k => (pieces x).thinVerts) (Finset.mem_univ (⟨b.1, hb⟩ : Fin k))) hPnew_disjX
          · exfalso; exact hab (Fin.ext (by omega))
        · intro a j
          by_cases ha : a.1 < k
          · simp only [pieces', ha, ↓reduceDIte]; exact hres_rng ⟨a.1, ha⟩ j
          · simp only [pieces', ha, ↓reduceDIte]
            rcases hPnew_res j with ⟨j', hj'⟩
            have haeq : a.1 = k := by omega
            have hval : (Pnew.resIdx j).1 = 5 * k + j'.1 := by rw [hj']
            rw [hval, haeq]; exact ⟨(by omega), (by omega)⟩
  obtain ⟨pieces, hpieces_disj, hpieces_res⟩ := hbuild_all ((L W.card) ^ 20) (le_refl _)
  -- Pigeonhole on `(pieces a).cycLen ∈ Finset.Icc 1 (D W.card)` (card = `D W.card`):
  have hpig : ∃ ℓ₀ ∈ Finset.Icc 1 (D W.card),
      600 * D W.card ≤ ((Finset.univ : Finset (Fin ((L W.card) ^ 20))).filter
        (fun a => (pieces a).cycLen = ℓ₀)).card := by
    by_contra hnone
    push Not at hnone
    have hmaps : ∀ a ∈ (Finset.univ : Finset (Fin ((L W.card) ^ 20))),
        (pieces a).cycLen ∈ Finset.Icc 1 (D W.card) := fun a _ =>
      Finset.mem_Icc.mpr ⟨by have := (pieces a).cycLen_ge; omega, (pieces a).cycLen_le⟩
    have hsum := Finset.card_eq_sum_card_fiberwise (f := fun a => (pieces a).cycLen) hmaps
    have hlt_sum : ∑ ℓ ∈ Finset.Icc 1 (D W.card),
        ((Finset.univ : Finset (Fin ((L W.card) ^ 20))).filter (fun a => (pieces a).cycLen = ℓ)).card ≤
        ∑ _ℓ ∈ Finset.Icc 1 (D W.card), (600 * D W.card - 1) :=
      Finset.sum_le_sum (fun ℓ hℓ => by have := hnone ℓ hℓ; omega)
    rw [Finset.card_univ, Fintype.card_fin] at hsum
    rw [Finset.sum_const, Nat.card_Icc, smul_eq_mul] at hlt_sum
    have hD_pos : 1 ≤ D W.card := by
      unfold D; have hL : 0 < L W.card := by have := hOk.L_ge; omega
      exact pow_pos hL 5
    have hsub : D W.card + 1 - 1 = D W.card := by omega
    rw [hsub] at hlt_sum
    have hle_mul : D W.card * (600 * D W.card - 1) < 600 * (D W.card) ^ 2 := by
      have hmul : D W.card * (600 * D W.card - 1) + D W.card = 600 * (D W.card) ^ 2 := by
        have h1 : 1 ≤ 600 * D W.card := by omega
        have h1' : (600 * D W.card - 1) + 1 = 600 * D W.card := by omega
        calc D W.card * (600 * D W.card - 1) + D W.card
            = D W.card * ((600 * D W.card - 1) + 1) := by ring
          _ = D W.card * (600 * D W.card) := by rw [h1']
          _ = 600 * (D W.card) ^ 2 := by ring
      omega
    have := hOk.pigeonhole_ok
    omega
  obtain ⟨ℓ₀, _, hfib_ge⟩ := hpig
  obtain ⟨Sel, hSel_sub, hSel_card⟩ := Finset.exists_subset_card_eq hfib_ge
  let eqv : Fin (600 * D W.card) ≃ Sel :=
    (Fintype.equivFinOfCardEq (by simpa [Fintype.card_coe] using hSel_card)).symm
  let pickPiece : Fin 3 → Fin 2 → Fin (100 * D W.card) → Fin ((L W.card) ^ 20) :=
    fun r side s => (eqv ⟨(r.1 * 2 + side.1) * (100 * D W.card) + s.1, by
      have hr := r.2; have hsd := side.2; have hs := s.2
      have hm : (r.1 * 2 + side.1) * (100 * D W.card) ≤ 5 * (100 * D W.card) :=
        Nat.mul_le_mul_right _ (by omega)
      omega⟩).1
  have hpick_inj : ∀ r₁ r₂ sd₁ sd₂ s₁ s₂,
      pickPiece r₁ sd₁ s₁ = pickPiece r₂ sd₂ s₂ → r₁ = r₂ ∧ sd₁ = sd₂ ∧ s₁ = s₂ := by
    intro r₁ r₂ sd₁ sd₂ s₁ s₂ heq
    have hsub := Subtype.ext heq
    have hinj := congrArg Fin.val (eqv.injective hsub)
    dsimp only at hinj
    have hs1 := s₁.2; have hs2 := s₂.2; have hsd1 := sd₁.2; have hsd2 := sd₂.2
    have hr1 := r₁.2; have hr2 := r₂.2
    have hDpos : 0 < 100 * D W.card := by
      unfold D; have hL : 0 < L W.card := by have := hOk.L_ge; omega
      have : 0 < (L W.card) ^ 5 := pow_pos hL 5; omega
    have hinj' : (100 * D W.card) * (r₁.1 * 2 + sd₁.1) + s₁.1 =
        (100 * D W.card) * (r₂.1 * 2 + sd₂.1) + s₂.1 := by
      rw [Nat.mul_comm (100 * D W.card), Nat.mul_comm (100 * D W.card)]; exact hinj
    have hq : r₁.1 * 2 + sd₁.1 = r₂.1 * 2 + sd₂.1 := by
      have := congrArg (· / (100 * D W.card)) hinj'
      simpa [Nat.mul_add_div hDpos, Nat.div_eq_of_lt hs1, Nat.div_eq_of_lt hs2] using this
    have hrem : s₁.1 = s₂.1 := by
      have := congrArg (· % (100 * D W.card)) hinj'
      simpa [Nat.mul_add_mod, Nat.mod_eq_of_lt hs1, Nat.mod_eq_of_lt hs2] using this
    exact ⟨Fin.ext (by omega), Fin.ext (by omega), Fin.ext hrem⟩
  have hpick_cyc : ∀ r side s, (pieces (pickPiece r side s)).cycLen = ℓ₀ := by
    intro r side s
    exact (Finset.mem_filter.mp (hSel_sub (eqv _).2)).2
  let Xpieces : Finset V := Finset.univ.biUnion (fun a : Fin ((L W.card) ^ 20) => (pieces a).thinVerts)
  have hXpieces_card : Xpieces.card ≤ (L W.card) ^ 20 * (3 * D W.card + 100) := by
    calc Xpieces.card ≤ ∑ a : Fin ((L W.card) ^ 20), (pieces a).thinVerts.card := Finset.card_biUnion_le
      _ ≤ ∑ _a : Fin ((L W.card) ^ 20), (3 * D W.card + 100) := Finset.sum_le_sum (fun a _ => (pieces a).thinVerts_card)
      _ = (L W.card) ^ 20 * (3 * D W.card + 100) := by simp
  let auxOf : Fin 3 → Fin (2 * (D W.card) ^ 3) → Fin (tRes W.card) :=
    fun r a => ⟨5 * (L W.card) ^ 20 + 2 + r.1 * (2 * (D W.card) ^ 3) + a.1, by
      have hr := r.2; have ha := a.2
      have hm : r.1 * (2 * (D W.card) ^ 3) ≤ 2 * (2 * (D W.card) ^ 3) :=
        Nat.mul_le_mul_right _ (by omega)
      omega⟩
  have hauxOf_inj : ∀ r₁ r₂ a₁ a₂, auxOf r₁ a₁ = auxOf r₂ a₂ → r₁ = r₂ ∧ a₁ = a₂ := by
    intro r₁ r₂ a₁ a₂ heq
    have hval := congrArg Fin.val heq
    simp only [auxOf] at hval
    have ha1 := a₁.2; have ha2 := a₂.2
    have hD3 : 0 < 2 * (D W.card) ^ 3 := by
      unfold D; have hL : 0 < L W.card := by have := hOk.L_ge; omega
      have : 0 < (L W.card) ^ 5 := pow_pos hL 5; positivity
    have hsub : (2 * (D W.card) ^ 3) * r₁.1 + a₁.1 = (2 * (D W.card) ^ 3) * r₂.1 + a₂.1 := by
      have h1 : r₁.1 * (2 * (D W.card) ^ 3) + a₁.1 = r₂.1 * (2 * (D W.card) ^ 3) + a₂.1 := by omega
      rw [Nat.mul_comm (2 * (D W.card) ^ 3), Nat.mul_comm (2 * (D W.card) ^ 3)]; exact h1
    have hq : r₁.1 = r₂.1 := by
      have := congrArg (· / (2 * (D W.card) ^ 3)) hsub
      simpa [Nat.mul_add_div hD3, Nat.div_eq_of_lt ha1, Nat.div_eq_of_lt ha2] using this
    rw [hq] at hsub
    exact ⟨Fin.ext hq, Fin.ext (by omega)⟩
  -- Now fix an arbitrary even target `p ∈ [2 D^3, 4 D^3]` and construct the 3 mutually disjoint routes!
  intro p hp_even hp_lo hp_hi
  have hmk_route : ∀ (r : Fin 3) (Xprev : Finset V),
      Xpieces ⊆ Xprev →
      Xprev.card ≤ (L W.card) ^ 20 * (3 * D W.card + 100) +
        r.1 * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) →
      ∃ (xStart yEnd : V) (_ : xStart ∈ (RS.res idxT).verts) (_ : yEnd ∈ (RS.res idxT').verts)
        (baseLen : ℕ) (connVerts : Finset V)
        (pathOf : ∀ k ≤ 100 * D W.card, (subG G W).Walk xStart yEnd),
        p / 2 - 30 * D W.card ≤ baseLen ∧
        baseLen ≤ p / 2 - 26 * D W.card ∧
        connVerts.card ≤ 3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) ∧
        Disjoint connVerts Xprev ∧
        Disjoint connVerts RS.allVerts ∧
        (∀ k (hk : k ≤ 100 * D W.card), (pathOf k hk).IsPath) ∧
        (∀ k (hk : k ≤ 100 * D W.card), (pathOf k hk).length = baseLen + 2 * k) ∧
        (∀ k (hk : k ≤ 100 * D W.card), ∀ w ∈ (pathOf k hk).support, w ≠ xStart → w ≠ yEnd →
          w ∈ connVerts ∪
            (Finset.univ.biUnion (fun s => (pieces (pickPiece r 0 s)).thinVerts ∪
              (pieces (pickPiece r 1 s)).thinVerts)) ∪
            (Finset.univ.biUnion (fun s => Finset.univ.biUnion (fun j : Fin 5 =>
              (RS.res ((pieces (pickPiece r 0 s)).resIdx j)).verts ∪
              (RS.res ((pieces (pickPiece r 1 s)).resIdx j)).verts))) ∪
            (Finset.univ.biUnion (fun a => (RS.res (auxOf r a)).verts))) := by
    intro r Xprev hXp_sub hXp_card
    have hroom : (Xprev.card : ℝ) + (3 * (D W.card) ^ 3 : ℝ) * (2 * (H W.card + 1) + 2) ≤ (L W.card : ℝ) ^ 40 := by
      have hr : r.1 + 1 ≤ 3 := by omega
      have h1 : Xprev.card + 3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) ≤
          (L W.card) ^ 20 * (3 * D W.card + 100) +
          (r.1 + 1) * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) := by
        have hm : (r.1 + 1) * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) =
            r.1 * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) +
            3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) := by ring
        omega
      have h2 : (r.1 + 1) * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) ≤
          10 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) := by
        have hm : 9 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) =
            3 * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) := by ring
        calc (r.1 + 1) * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2))
            ≤ 3 * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) := Nat.mul_le_mul_right _ hr
          _ = 9 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) := hm.symm
          _ ≤ 10 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) :=
              Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ (by decide))
      have h3 : Xprev.card + 3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2) ≤ (L W.card) ^ 40 :=
        le_trans h1 (le_trans (Nat.add_le_add_left h2 _) hOk.thin_excl_ok)
      exact_mod_cast h3
    apply build_one_route G hW hOk RS hTT' hp_lo hp_hi ℓ₀
      (fun s => pieces (pickPiece r 0 s)) (fun s => pieces (pickPiece r 1 s))
      (fun s => hpick_cyc r 0 s) (fun s => hpick_cyc r 1 s)
      (auxOf r) (fun a b h => (hauxOf_inj r r a b h).2)
      (fun a => ⟨fun h => by have := congrArg Fin.val h; simp [auxOf, idxT] at this; omega,
        fun h => by have := congrArg Fin.val h; simp [auxOf, idxT'] at this; omega⟩)
      (fun s => ⟨Finset.Subset.trans (Finset.subset_biUnion_of_mem
          (fun a : Fin ((L W.card) ^ 20) => (pieces a).thinVerts) (Finset.mem_univ _)) hXp_sub,
        Finset.Subset.trans (Finset.subset_biUnion_of_mem
          (fun a : Fin ((L W.card) ^ 20) => (pieces a).thinVerts) (Finset.mem_univ _)) hXp_sub⟩)
      (fun s t => hpieces_disj _ _ (fun h => by have := (hpick_inj r r 0 1 s t h).2.1; cases this))
      (fun s t hst => hpieces_disj _ _ (fun h => hst (hpick_inj r r 0 0 s t h).2.2))
      (fun s t hst => hpieces_disj _ _ (fun h => hst (hpick_inj r r 1 1 s t h).2.2))
      (fun s j => ⟨fun h => by have := (hpieces_res (pickPiece r 0 s) j).2; rw [h] at this; simp [idxT] at this,
        fun h => by have := (hpieces_res (pickPiece r 0 s) j).2; rw [h] at this; simp [idxT'] at this,
        fun h => by have := (hpieces_res (pickPiece r 1 s) j).2; rw [h] at this; simp [idxT] at this,
        fun h => by have := (hpieces_res (pickPiece r 1 s) j).2; rw [h] at this; simp [idxT'] at this⟩)
      (fun s t i j heq => by
        have h1 := (hpieces_res (pickPiece r 0 s) i).1
        have h2 := (hpieces_res (pickPiece r 1 t) j).1
        rw [heq] at h1
        have hpk : pickPiece r 0 s = pickPiece r 1 t := Fin.ext (h1.symm.trans h2)
        have := (hpick_inj r r 0 1 s t hpk).2.1; cases this)
      (fun s t hst i j heq => by
        have h1 := (hpieces_res (pickPiece r 0 s) i).1
        have h2 := (hpieces_res (pickPiece r 0 t) j).1
        rw [heq] at h1
        exact hst (hpick_inj r r 0 0 s t (Fin.ext (h1.symm.trans h2))).2.2)
      (fun s t hst i j heq => by
        have h1 := (hpieces_res (pickPiece r 1 s) i).1
        have h2 := (hpieces_res (pickPiece r 1 t) j).1
        rw [heq] at h1
        exact hst (hpick_inj r r 1 1 s t (Fin.ext (h1.symm.trans h2))).2.2)
      (fun s a j => ⟨fun h => by have := (hpieces_res (pickPiece r 0 s) j).2; rw [h] at this; simp [auxOf] at this; omega,
        fun h => by have := (hpieces_res (pickPiece r 1 s) j).2; rw [h] at this; simp [auxOf] at this; omega⟩)
      hroom
  -- Construct Route 0, Route 1, Route 2 sequentially!
  obtain ⟨x0, y0, hx0, hy0, b0, c0, path0, hb0_lo, hb0_hi, hc0_c, hc0_dX, hc0_dR, hp0_p, hp0_l, hp0_i⟩ :=
    hmk_route 0 Xpieces (Finset.Subset.refl _) (by simpa using hXpieces_card)
  let X1 := Xpieces ∪ c0
  have hX1_card : X1.card ≤ (L W.card) ^ 20 * (3 * D W.card + 100) +
      1 * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) := by
    have h1 : X1.card ≤ Xpieces.card + c0.card := Finset.card_union_le Xpieces c0; omega
  obtain ⟨x1, y1, hx1, hy1, b1, c1, path1, hb1_lo, hb1_hi, hc1_c, hc1_dX, hc1_dR, hp1_p, hp1_l, hp1_i⟩ :=
    hmk_route 1 X1 Finset.subset_union_left hX1_card
  let X2 := X1 ∪ c1
  have hX2_card : X2.card ≤ (L W.card) ^ 20 * (3 * D W.card + 100) +
      2 * (3 * (D W.card) ^ 3 * (2 * (H W.card + 1) + 2)) := by
    have h1 : X2.card ≤ X1.card + c1.card := Finset.card_union_le X1 c1; omega
  obtain ⟨x2, y2, hx2, hy2, b2, c2, path2, hb2_lo, hb2_hi, hc2_c, hc2_dX, hc2_dR, hp2_p, hp2_l, hp2_i⟩ :=
    hmk_route 2 X2 (Finset.Subset.trans Finset.subset_union_left Finset.subset_union_left) hX2_card
  -- Helper: any two routes `r₁ < r₂` have completely disjoint internal vertices (and avoid `T, T'` internally)!
  have hint_disj : ∀ (r₁ r₂ : Fin 3), r₁ ≠ r₂ →
      ∀ (cA cB : Finset V), Disjoint cA RS.allVerts → Disjoint cB RS.allVerts →
      Disjoint cA Xpieces → Disjoint cB Xpieces → Disjoint cA cB →
      ∀ w,
        w ∈ cA ∪
          (Finset.univ.biUnion (fun s => (pieces (pickPiece r₁ 0 s)).thinVerts ∪ (pieces (pickPiece r₁ 1 s)).thinVerts)) ∪
          (Finset.univ.biUnion (fun s => Finset.univ.biUnion (fun j : Fin 5 =>
            (RS.res ((pieces (pickPiece r₁ 0 s)).resIdx j)).verts ∪ (RS.res ((pieces (pickPiece r₁ 1 s)).resIdx j)).verts))) ∪
          (Finset.univ.biUnion (fun a => (RS.res (auxOf r₁ a)).verts)) →
        (w ∉ (RS.res idxT).verts ∧ w ∉ (RS.res idxT').verts) ∧
        w ∉ cB ∪
          (Finset.univ.biUnion (fun s => (pieces (pickPiece r₂ 0 s)).thinVerts ∪ (pieces (pickPiece r₂ 1 s)).thinVerts)) ∪
          (Finset.univ.biUnion (fun s => Finset.univ.biUnion (fun j : Fin 5 =>
            (RS.res ((pieces (pickPiece r₂ 0 s)).resIdx j)).verts ∪ (RS.res ((pieces (pickPiece r₂ 1 s)).resIdx j)).verts))) ∪
          (Finset.univ.biUnion (fun a => (RS.res (auxOf r₂ a)).verts)) := by
    intro r₁ r₂ hne cA cB hcA_dR hcB_dR hcA_dX hcB_dX hcAB w hwA
    have hthin_in_X : ∀ r s (sd : Fin 2), (pieces (pickPiece r sd s)).thinVerts ⊆ Xpieces :=
      fun r s sd => Finset.subset_biUnion_of_mem (fun a : Fin ((L W.card) ^ 20) => (pieces a).thinVerts) (Finset.mem_univ _)
    -- Split `hwA` into 4 cases: `cA`, thin of `r₁`, piece-res of `r₁`, aux-res of `r₁`:
    have hwA_cases : (w ∈ cA ∧ w ∉ RS.allVerts ∧ w ∉ Xpieces) ∨
        (∃ sd : Fin 2, ∃ s, w ∈ (pieces (pickPiece r₁ sd s)).thinVerts ∧ w ∉ RS.allVerts ∧ w ∈ Xpieces) ∨
        (∃ sd : Fin 2, ∃ s, ∃ j : Fin 5, w ∈ (RS.res ((pieces (pickPiece r₁ sd s)).resIdx j)).verts) ∨
        (∃ a, w ∈ (RS.res (auxOf r₁ a)).verts) := by
      rcases Finset.mem_union.mp hwA with h123 | h4
      · rcases Finset.mem_union.mp h123 with h12 | h3
        · rcases Finset.mem_union.mp h12 with h1 | h2
          · exact Or.inl ⟨h1, Finset.disjoint_left.mp hcA_dR h1, Finset.disjoint_left.mp hcA_dX h1⟩
          · rcases Finset.mem_biUnion.mp h2 with ⟨s, _, hws⟩
            rcases Finset.mem_union.mp hws with h0 | h1'
            · exact Or.inr (Or.inl ⟨0, s, h0,
                Finset.disjoint_left.mp (pieces _).thinVerts_disj_res h0, hthin_in_X r₁ s 0 h0⟩)
            · exact Or.inr (Or.inl ⟨1, s, h1',
                Finset.disjoint_left.mp (pieces _).thinVerts_disj_res h1', hthin_in_X r₁ s 1 h1'⟩)
        · rcases Finset.mem_biUnion.mp h3 with ⟨s, _, hws⟩
          rcases Finset.mem_biUnion.mp hws with ⟨j, _, hwj⟩
          rcases Finset.mem_union.mp hwj with h0 | h1'
          · exact Or.inr (Or.inr (Or.inl ⟨0, s, j, h0⟩))
          · exact Or.inr (Or.inr (Or.inl ⟨1, s, j, h1'⟩))
      · rcases Finset.mem_biUnion.mp h4 with ⟨a, _, hwa⟩
        exact Or.inr (Or.inr (Or.inr ⟨a, hwa⟩))
    have hnotTT' : w ∉ (RS.res idxT).verts ∧ w ∉ (RS.res idxT').verts := by
      rcases hwA_cases with ⟨_, hnr, _⟩ | ⟨_, _, _, hnr, _⟩ | ⟨sd, s, j, hwj⟩ | ⟨a, hwa⟩
      · exact ⟨fun h => hnr (Finset.mem_biUnion.mpr ⟨idxT, Finset.mem_univ _, h⟩),
          fun h => hnr (Finset.mem_biUnion.mpr ⟨idxT', Finset.mem_univ _, h⟩)⟩
      · exact ⟨fun h => hnr (Finset.mem_biUnion.mpr ⟨idxT, Finset.mem_univ _, h⟩),
          fun h => hnr (Finset.mem_biUnion.mpr ⟨idxT', Finset.mem_univ _, h⟩)⟩
      · have hlt := (hpieces_res (pickPiece r₁ sd s) j).2
        exact ⟨fun h => Finset.disjoint_left.mp (RS.disjoint _ idxT (fun e => by rw [e] at hlt; simp [idxT] at hlt)) hwj h,
          fun h => Finset.disjoint_left.mp (RS.disjoint _ idxT' (fun e => by rw [e] at hlt; simp [idxT'] at hlt)) hwj h⟩
      · exact ⟨fun h => Finset.disjoint_left.mp (RS.disjoint (auxOf r₁ a) idxT (fun e => by
            have := congrArg Fin.val e; simp [auxOf, idxT] at this; omega)) hwa h,
          fun h => Finset.disjoint_left.mp (RS.disjoint (auxOf r₁ a) idxT' (fun e => by
            have := congrArg Fin.val e; simp [auxOf, idxT'] at this; omega)) hwa h⟩
    refine ⟨hnotTT', ?_⟩
    intro hwB
    have hwB_cases : (w ∈ cB ∧ w ∉ RS.allVerts ∧ w ∉ Xpieces) ∨
        (∃ sd : Fin 2, ∃ s, w ∈ (pieces (pickPiece r₂ sd s)).thinVerts ∧ w ∉ RS.allVerts ∧ w ∈ Xpieces) ∨
        (∃ sd : Fin 2, ∃ s, ∃ j : Fin 5, w ∈ (RS.res ((pieces (pickPiece r₂ sd s)).resIdx j)).verts) ∨
        (∃ a, w ∈ (RS.res (auxOf r₂ a)).verts) := by
      rcases Finset.mem_union.mp hwB with h123 | h4
      · rcases Finset.mem_union.mp h123 with h12 | h3
        · rcases Finset.mem_union.mp h12 with h1 | h2
          · exact Or.inl ⟨h1, Finset.disjoint_left.mp hcB_dR h1, Finset.disjoint_left.mp hcB_dX h1⟩
          · rcases Finset.mem_biUnion.mp h2 with ⟨s, _, hws⟩
            rcases Finset.mem_union.mp hws with h0 | h1'
            · exact Or.inr (Or.inl ⟨0, s, h0,
                Finset.disjoint_left.mp (pieces _).thinVerts_disj_res h0, hthin_in_X r₂ s 0 h0⟩)
            · exact Or.inr (Or.inl ⟨1, s, h1',
                Finset.disjoint_left.mp (pieces _).thinVerts_disj_res h1', hthin_in_X r₂ s 1 h1'⟩)
        · rcases Finset.mem_biUnion.mp h3 with ⟨s, _, hws⟩
          rcases Finset.mem_biUnion.mp hws with ⟨j, _, hwj⟩
          rcases Finset.mem_union.mp hwj with h0 | h1'
          · exact Or.inr (Or.inr (Or.inl ⟨0, s, j, h0⟩))
          · exact Or.inr (Or.inr (Or.inl ⟨1, s, j, h1'⟩))
      · rcases Finset.mem_biUnion.mp h4 with ⟨a, _, hwa⟩
        exact Or.inr (Or.inr (Or.inr ⟨a, hwa⟩))
    rcases hwA_cases with ⟨hwcA, hnrA, hnXA⟩ | ⟨sd1, s1, hwt1, hnrA, hwXA⟩ | ⟨sd1, s1, j1, hwr1⟩ | ⟨a1, hwa1⟩
    · rcases hwB_cases with ⟨hwcB, _, _⟩ | ⟨_, _, _, _, hwXB⟩ | ⟨sd2, s2, j2, hwr2⟩ | ⟨a2, hwa2⟩
      · exact Finset.disjoint_left.mp hcAB hwcA hwcB
      · exact hnXA hwXB
      · exact hnrA (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, hwr2⟩)
      · exact hnrA (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, hwa2⟩)
    · rcases hwB_cases with ⟨_, _, hnXB⟩ | ⟨sd2, s2, hwt2, _, _⟩ | ⟨sd2, s2, j2, hwr2⟩ | ⟨a2, hwa2⟩
      · exact hnXB hwXA
      · exact Finset.disjoint_left.mp (hpieces_disj _ _ (fun h => hne (hpick_inj r₁ r₂ sd1 sd2 s1 s2 h).1)) hwt1 hwt2
      · exact hnrA (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, hwr2⟩)
      · exact hnrA (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, hwa2⟩)
    · rcases hwB_cases with ⟨_, hnrB, _⟩ | ⟨_, _, _, hnrB, _⟩ | ⟨sd2, s2, j2, hwr2⟩ | ⟨a2, hwa2⟩
      · exact hnrB (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, hwr1⟩)
      · exact hnrB (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, hwr1⟩)
      · apply Finset.disjoint_left.mp (RS.disjoint _ _ ?_) hwr1 hwr2
        intro heq
        have h1 := (hpieces_res (pickPiece r₁ sd1 s1) j1).1
        have h2 := (hpieces_res (pickPiece r₂ sd2 s2) j2).1
        rw [heq] at h1
        exact hne (hpick_inj r₁ r₂ sd1 sd2 s1 s2 (Fin.ext (h1.symm.trans h2))).1
      · apply Finset.disjoint_left.mp (RS.disjoint _ _ ?_) hwr1 hwa2
        intro heq; have hlt := (hpieces_res (pickPiece r₁ sd1 s1) j1).2
        rw [heq] at hlt; simp [auxOf] at hlt; omega
    · rcases hwB_cases with ⟨_, hnrB, _⟩ | ⟨_, _, _, hnrB, _⟩ | ⟨sd2, s2, j2, hwr2⟩ | ⟨a2, hwa2⟩
      · exact hnrB (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, hwa1⟩)
      · exact hnrB (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, hwa1⟩)
      · apply Finset.disjoint_left.mp (RS.disjoint _ _ ?_) hwa1 hwr2
        intro heq; have hlt := (hpieces_res (pickPiece r₂ sd2 s2) j2).2
        rw [← heq] at hlt; simp [auxOf] at hlt; omega
      · apply Finset.disjoint_left.mp (RS.disjoint _ _ ?_) hwa1 hwa2
        intro heq; exact hne (hauxOf_inj r₁ r₂ a1 a2 heq).1
  -- Build the 3 pairwise tree paths in `T` and 3 pairwise tree paths in `T'`:
  obtain ⟨tT01, htT01_p, htT01_l, htT01_e⟩ := (RS.res idxT).treePath x0 hx0 x1 hx1
  obtain ⟨tT12, htT12_p, htT12_l, htT12_e⟩ := (RS.res idxT).treePath x1 hx1 x2 hx2
  obtain ⟨tT20, htT20_p, htT20_l, htT20_e⟩ := (RS.res idxT).treePath x2 hx2 x0 hx0
  obtain ⟨tT'01, htT'01_p, htT'01_l, htT'01_e⟩ := (RS.res idxT').treePath y0 hy0 y1 hy1
  obtain ⟨tT'12, htT'12_p, htT'12_l, htT'12_e⟩ := (RS.res idxT').treePath y1 hy1 y2 hy2
  obtain ⟨tT'20, htT'20_p, htT'20_l, htT'20_e⟩ := (RS.res idxT').treePath y2 hy2 y0 hy0
  -- Sum of 3 pairwise tree-path lengths is EVEN (bipartite parity!), so at least one of the 3
  -- base cycles `q01, q12, q20` has EVEN length!
  have hT_even : Even (tT01.length + tT12.length + tT20.length) := by
    rcases htT01_e with ⟨k1, hk1⟩; rcases htT12_e with ⟨k2, hk2⟩; rcases htT20_e with ⟨k3, hk3⟩
    rw [Nat.even_iff]; omega
  have hT'_even : Even (tT'01.length + tT'12.length + tT'20.length) := by
    rcases htT'01_e with ⟨k1, hk1⟩; rcases htT'12_e with ⟨k2, hk2⟩; rcases htT'20_e with ⟨k3, hk3⟩
    rw [Nat.even_iff]; omega
  -- Unified cycle-closing helper for ANY two routes `(A, B)` with even base length `q`!
  have hclose : ∀ (xA xB yA yB : V),
      xA ∈ (RS.res idxT).verts → xB ∈ (RS.res idxT).verts →
      yA ∈ (RS.res idxT').verts → yB ∈ (RS.res idxT').verts →
      ∀ (bA bB : ℕ)
        (pA : ∀ k ≤ 100 * D W.card, (subG G W).Walk xA yA)
        (pB : (subG G W).Walk xB yB)
        (tT : (subG G (RS.res idxT).verts).Walk xA xB)
        (tT' : (subG G (RS.res idxT').verts).Walk yA yB),
      p / 2 - 30 * D W.card ≤ bA → bA ≤ p / 2 - 26 * D W.card →
      p / 2 - 30 * D W.card ≤ bB → bB ≤ p / 2 - 26 * D W.card →
      tT.IsPath → tT.length ≤ 2 * H W.card →
      tT'.IsPath → tT'.length ≤ 2 * H W.card →
      (∀ k (hk : k ≤ 100 * D W.card), (pA k hk).IsPath ∧ (pA k hk).length = bA + 2 * k) →
      (pB.IsPath ∧ pB.length = bB) →
      (∀ k (hk : k ≤ 100 * D W.card), ∀ w ∈ (pA k hk).support, w ≠ xA → w ≠ yA →
        w ∉ (RS.res idxT).verts ∧ w ∉ (RS.res idxT').verts ∧ w ∉ pB.support) →
      (∀ w ∈ pB.support, w ≠ xB → w ≠ yB →
        w ∉ (RS.res idxT).verts ∧ w ∉ (RS.res idxT').verts) →
      Even (bA + tT'.length + bB + tT.length) →
      HasSimpleCycleOfLen (subG G W) p := by
    intro xA xB yA yB hxA hxB hyA hyB bA bB pA pB tT tT' hbAlo hbAhi hbBlo hbBhi
      htTp htTl htT'p htT'l hpA hpB hA_disj hB_int hq_even
    let q := bA + tT'.length + bB + tT.length
    have htd := hOk.tree_diam_le_D
    have hD3 := hOk.D_cubed_ge
    have hq_le_p : q ≤ p := by
      rcases hp_even with ⟨hp2, hpeq⟩; omega
    have hp_sub_q_le : p - q ≤ 60 * D W.card := by
      rcases hp_even with ⟨hp2, hpeq⟩; omega
    let δ := (p - q) / 2
    have hδ_le : δ ≤ 100 * D W.card := by omega
    have hq_add : q + 2 * δ = p := by
      rcases hp_even with ⟨_, _⟩
      rcases hq_even with ⟨_, _⟩
      omega
    let rA := pA δ hδ_le
    let tTW : (subG G W).Walk xA xB := tT.mapLe (subG_mono G (RS.res idxT).verts_sub_W)
    let tT'W : (subG G W).Walk yA yB := tT'.mapLe (subG_mono G (RS.res idxT').verts_sub_W)
    have htTW_sub : ∀ z ∈ tTW.support, z ∈ (RS.res idxT).verts := by
      intro z hz; rw [walk_support_mapLe] at hz; exact walk_support_subset_of_subG tT hxA z hz
    have htT'W_sub : ∀ z ∈ tT'W.support, z ∈ (RS.res idxT').verts := by
      intro z hz; rw [walk_support_mapLe] at hz; exact walk_support_subset_of_subG tT' hyA z hz
    let P_half : (subG G W).Walk xA yB := rA.append tT'W
    let Q_half : (subG G W).Walk yB xA := pB.reverse.append tTW.reverse
    have hP_path : P_half.IsPath := by
      apply isPath_append_of_disj (hpA δ hδ_le).1 (htT'p.mapLe _)
      intro z h1 h2; by_contra hzy
      have hzT' := htT'W_sub z h2
      have hzx : z ≠ xA := fun h => Finset.disjoint_left.mp (RS.disjoint idxT idxT' hTT') (h ▸ hxA) hzT'
      exact (hA_disj δ hδ_le z h1 hzx hzy).2.1 hzT'
    have hQ_path : Q_half.IsPath := by
      apply isPath_append_of_disj hpB.1.reverse (htTp.mapLe _).reverse
      intro z h1 h2; by_contra hzxB
      rw [SimpleGraph.Walk.support_reverse, List.mem_reverse] at h1 h2
      have hzT := htTW_sub z h2
      have hzy : z ≠ yB := fun h => Finset.disjoint_left.mp (RS.disjoint idxT idxT' hTT') hzT (h ▸ hyB)
      exact (hB_int z h1 hzxB hzy).1 hzT
    have hcyc : (P_half.append Q_half).IsCycle := by
      apply isCycle_append_of_disj hP_path hQ_path
      · have hlen_eq : P_half.length + Q_half.length = p := by
          simp only [P_half, Q_half, rA, tTW, tT'W, SimpleGraph.Walk.length_append,
            SimpleGraph.Walk.length_reverse, walk_length_mapLe, (hpA δ hδ_le).2, hpB.2]
          omega
        omega
      · intro z hzP hzQ
        rcases walk_support_append_mem _ _ hzP with hzA | hzT'
        · rcases walk_support_append_mem _ _ hzQ with hzB | hzT
          · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse] at hzB
            by_cases hzxA : z = xA
            · exact Or.inl hzxA
            · by_cases hzyA : z = yA
              · subst hzyA
                by_cases hzyB : z = yB
                · exact Or.inr hzyB
                · by_cases hzxB : z = xB
                  · exact absurd (hzxB ▸ hxB) (Finset.disjoint_right.mp (RS.disjoint idxT idxT' hTT') hyA)
                  · exact absurd hyA (hB_int z hzB hzxB hzyB).2
              · exact absurd hzB (hA_disj δ hδ_le z hzA hzxA hzyA).2.2
          · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse] at hzT
            have hzTm := htTW_sub z hzT
            by_cases hzxA : z = xA
            · exact Or.inl hzxA
            · by_cases hzyA : z = yA
              · exact absurd hzTm (Finset.disjoint_right.mp (RS.disjoint idxT idxT' hTT') (hzyA ▸ hyA))
              · exact absurd hzTm (hA_disj δ hδ_le z hzA hzxA hzyA).1
        · have hzT'm := htT'W_sub z hzT'
          rcases walk_support_append_mem _ _ hzQ with hzB | hzT
          · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse] at hzB
            by_cases hzyB : z = yB
            · exact Or.inr hzyB
            · by_cases hzxB : z = xB
              · exact absurd (hzxB ▸ hxB) (Finset.disjoint_right.mp (RS.disjoint idxT idxT' hTT') hzT'm)
              · exact absurd hzT'm (hB_int z hzB hzxB hzyB).2
          · rw [SimpleGraph.Walk.support_reverse, List.mem_reverse] at hzT
            exact absurd (htTW_sub z hzT) (Finset.disjoint_right.mp (RS.disjoint idxT idxT' hTT') hzT'm)
    refine ⟨xA, P_half.append Q_half, hcyc, ?_⟩
    simp only [P_half, Q_half, rA, tTW, tT'W, SimpleGraph.Walk.length_append,
      SimpleGraph.Walk.length_reverse, walk_length_mapLe, (hpA δ hδ_le).2, hpB.2]
    omega
  -- Check which of `q01`, `q12`, `q20` is even (at least one MUST be even since their sum is even!):
  have hsum_even : Even ((b0 + tT'01.length + b1 + tT01.length) +
      (b1 + tT'12.length + b2 + tT12.length) + (b2 + tT'20.length + b0 + tT20.length)) := by
    rcases hT_even with ⟨k1, hk1⟩; rcases hT'_even with ⟨k2, hk2⟩
    rw [Nat.even_iff]; omega
  have h01_disj : Disjoint c0 c1 := (Disjoint.mono_right Finset.subset_union_right hc1_dX).symm
  have h02_disj : Disjoint c0 c2 :=
    (Disjoint.mono_right (Finset.Subset.trans Finset.subset_union_right Finset.subset_union_left) hc2_dX).symm
  have h12_disj : Disjoint c1 c2 := (Disjoint.mono_right Finset.subset_union_right hc2_dX).symm
  have hc1_dXp : Disjoint c1 Xpieces := Disjoint.mono_right Finset.subset_union_left hc1_dX
  have hc2_dXp : Disjoint c2 Xpieces :=
    Disjoint.mono_right (Finset.Subset.trans Finset.subset_union_left Finset.subset_union_left) hc2_dX
  by_cases he01 : Even (b0 + tT'01.length + b1 + tT01.length)
  · apply hclose x0 x1 y0 y1 hx0 hx1 hy0 hy1 b0 b1 path0 (path1 0 (Nat.zero_le _)) tT01 tT'01
      hb0_lo hb0_hi hb1_lo hb1_hi htT01_p htT01_l htT'01_p htT'01_l
      (fun k hk => ⟨hp0_p k hk, hp0_l k hk⟩) ⟨hp1_p 0 _, by simpa using hp1_l 0 _⟩
      (fun k hk w hw hwx hwy => by
        have hd := hint_disj 0 1 (by decide) c0 c1 hc0_dR hc1_dR hc0_dX hc1_dXp h01_disj w (hp0_i k hk w hw hwx hwy)
        refine ⟨hd.1.1, hd.1.2, fun hw1 => ?_⟩
        by_cases hwx1 : w = x1
        · exact hd.1.1 (hwx1 ▸ hx1)
        · by_cases hwy1 : w = y1
          · exact hd.1.2 (hwy1 ▸ hy1)
          · exact hd.2 (hp1_i 0 _ w hw1 hwx1 hwy1))
      (fun w hw hwx hwy =>
        (hint_disj 1 0 (by decide) c1 c0 hc1_dR hc0_dR hc1_dXp hc0_dX h01_disj.symm w (hp1_i 0 _ w hw hwx hwy)).1)
      he01
  · by_cases he12 : Even (b1 + tT'12.length + b2 + tT12.length)
    · apply hclose x1 x2 y1 y2 hx1 hx2 hy1 hy2 b1 b2 path1 (path2 0 (Nat.zero_le _)) tT12 tT'12
        hb1_lo hb1_hi hb2_lo hb2_hi htT12_p htT12_l htT'12_p htT'12_l
        (fun k hk => ⟨hp1_p k hk, hp1_l k hk⟩) ⟨hp2_p 0 _, by simpa using hp2_l 0 _⟩
        (fun k hk w hw hwx hwy => by
          have hd := hint_disj 1 2 (by decide) c1 c2 hc1_dR hc2_dR hc1_dXp hc2_dXp h12_disj w (hp1_i k hk w hw hwx hwy)
          refine ⟨hd.1.1, hd.1.2, fun hw2 => ?_⟩
          by_cases hwx2 : w = x2
          · exact hd.1.1 (hwx2 ▸ hx2)
          · by_cases hwy2 : w = y2
            · exact hd.1.2 (hwy2 ▸ hy2)
            · exact hd.2 (hp2_i 0 _ w hw2 hwx2 hwy2))
        (fun w hw hwx hwy =>
          (hint_disj 2 1 (by decide) c2 c1 hc2_dR hc1_dR hc2_dXp hc1_dXp h12_disj.symm w (hp2_i 0 _ w hw hwx hwy)).1)
        he12
    · have he20 : Even (b2 + tT'20.length + b0 + tT20.length) := by
        rw [Nat.even_iff] at he01 he12 hsum_even ⊢; omega
      apply hclose x2 x0 y2 y0 hx2 hx0 hy2 hy0 b2 b0 path2 (path0 0 (Nat.zero_le _)) tT20 tT'20
        hb2_lo hb2_hi hb0_lo hb0_hi htT20_p htT20_l htT'20_p htT'20_l
        (fun k hk => ⟨hp2_p k hk, hp2_l k hk⟩) ⟨hp0_p 0 _, by simpa using hp0_l 0 _⟩
        (fun k hk w hw hwx hwy => by
          have hd := hint_disj 2 0 (by decide) c2 c0 hc2_dR hc0_dR hc2_dXp hc0_dX h02_disj.symm w (hp2_i k hk w hw hwx hwy)
          refine ⟨hd.1.1, hd.1.2, fun hw0 => ?_⟩
          by_cases hwx0 : w = x0
          · exact hd.1.1 (hwx0 ▸ hx0)
          · by_cases hwy0 : w = y0
            · exact hd.1.2 (hwy0 ▸ hy0)
            · exact hd.2 (hp0_i 0 _ w hw0 hwx0 hwy0))
        (fun w hw hwx hwy =>
          (hint_disj 0 2 (by decide) c0 c2 hc0_dR hc2_dR hc0_dX hc2_dXp h02_disj w (hp0_i 0 _ w hw hwx hwy)).1)
        he20

/-! ## Section 4: Main Theorem C (Unbounded-Degree Large-Girth Erdős–Gyárfás) -/
end RouteAssembly

end Erdos64VivianAssembly
#print axioms Erdos64VivianAssembly.core_even_cycles
