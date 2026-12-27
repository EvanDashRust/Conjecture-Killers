/- Internal-disjoint extraction adapted from RA Fangtang's verified split-flow proof and Pass 254. The disjointness of same-side endpoint sets is not needed. -/
import VivianApexConnectivity
namespace VivianPortFlow
open SimpleGraph TheoremC
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [DecidableEq V] {portCount : Nat}
variable {G : SimpleGraph V} {Ord : Finset V} {S T : Fin portCount→Finset V}
namespace Flow01
lemma extract_internally_disjoint_paths (F : Flow01 G Ord S T) (hval5 : F.val = portCount)
    (hS_disj_Ord : ∀ i, Disjoint (S i) Ord)
    (hT_disj_Ord : ∀ q, Disjoint (T q) Ord)
    (hS_disj_T : ∀ i q, Disjoint (S i) (T q)) :
    ∃ (perm : Equiv.Perm (Fin portCount))
      (sPt : Fin portCount → V) (tPt : Fin portCount → V)
      (paths : ∀ i : Fin portCount, G.Walk (sPt i) (tPt i)),
      (∀ i, sPt i ∈ S i) ∧
      (∀ i, tPt i ∈ T (perm i)) ∧
      (∀ i, (paths i).IsPath) ∧
      (∀ i, 2 ≤ (paths i).length) ∧
      (∀ i, ∀ w ∈ (paths i).support, w ≠ sPt i → w ≠ tPt i → w ∈ Ord) ∧
      (∀ i j, i ≠ j → ∀ w ∈ Ord, w∈(paths i).support → w ∉ (paths j).support) ∧
      (∑ i : Fin portCount, (paths i).length) ≤ F.arcs.card := by
  have hallS : ∀ i : Fin portCount, F.usedS i := by
    have hcard : (Finset.univ.filter (fun i : Fin portCount => F.usedS i)).card = (Finset.univ : Finset (Fin portCount)).card := by
      simpa [val] using hval5
    have heq : Finset.univ.filter (fun i : Fin portCount => F.usedS i) = Finset.univ :=
      Finset.eq_of_subset_of_card_le (Finset.filter_subset _ Finset.univ) (le_of_eq hcard.symm)
    intro i
    have : i ∈ Finset.univ.filter (fun i : Fin portCount => F.usedS i) := by
      rw [heq]; exact Finset.mem_univ i
    exact (Finset.mem_filter.mp this).2
  let pathOf : Fin portCount → List (FNode V portCount) := fun i => F.traceNodes (F.arcs.card + 1) (.gateS i)
  have hends : ∀ i : Fin portCount, (pathOf i).Nodup ∧
      ∃ q : Fin portCount, (pathOf i).getLast? = some (.gateT q) :=
    fun i => traceNodes_ends_at_gateT F (hallS i)
  let targetOf : Fin portCount → Fin portCount := fun i => Classical.choose (hends i).2
  have htarget_spec : ∀ i : Fin portCount, (pathOf i).getLast? = some (.gateT (targetOf i)) :=
    fun i => Classical.choose_spec (hends i).2
  -- Paths `pathOf i` and `pathOf j` (`i ≠ j`) are completely vertex-disjoint!
  have hpaths_disj : ∀ i j : Fin portCount, i ≠ j → ∀ x ∈ pathOf i, x ∉ pathOf j := by
    -- Suppose `x ∈ pathOf i` and `x ∈ pathOf j`: step backward along `in_arc_unique`!
    intro i j hij x hxi hxj
    -- Find index `a` in `pathOf i` and `b` in `pathOf j` with `= some x` and minimize `a + b`!
    have hex : ∃ n : ℕ, ∃ a b : ℕ, a + b = n ∧
        (pathOf i)[a]? = some x ∧ (pathOf j)[b]? = some x := by
      rcases List.getElem_of_mem hxi with ⟨a, ha, hax⟩
      rcases List.getElem_of_mem hxj with ⟨b, hb, hbx⟩
      exact ⟨a + b, a, b, rfl, by rw [List.getElem?_eq_getElem ha, hax],
        by rw [List.getElem?_eq_getElem hb, hbx]⟩
    -- Actually induct on `a`!
    have haux : ∀ (a b : ℕ) (y : FNode V portCount), (pathOf i)[a]? = some y → (pathOf j)[b]? = some y → False := by
      intro a
      induction a with
      | zero =>
          intro b y ha hb
          have hy : y = .gateS i := by
            have hh : (pathOf i).head? = some (.gateS i) := traceNodes_head F (F.arcs.card + 1) (.gateS i)
            cases hp : pathOf i with
            | nil => rw [hp] at ha; cases ha
            | cons u tl => rw [hp] at ha hh; simp at ha hh; exact ha.symm.trans hh
          subst hy
          cases b with
          | zero =>
              have hj : (FNode.gateS i : FNode V portCount) = .gateS j := by
                have hh : (pathOf j).head? = some (.gateS j) := traceNodes_head F (F.arcs.card + 1) (.gateS j)
                cases hp : pathOf j with
                | nil => rw [hp] at hb; cases hb
                | cons u tl => rw [hp] at hb hh; simp at hb hh; exact hb.symm.trans hh
              exact hij (FNode.gateS.inj hj)
          | succ b' =>
              have hblt : b' < (pathOf j).length := by
                rcases List.getElem?_eq_some_iff.mp hb with ⟨h, _⟩; omega
              have hprev : ((pathOf j)[b'], .gateS i) ∈ F.arcs := by
                apply traceNodes_arcs_sub F _ _
                have hf : ∀ (ys : List (FNode V portCount)) (k : ℕ) (u v : FNode V portCount),
                    ys[k]? = some u → ys[k + 1]? = some v → (u, v) ∈ listArcs ys := by
                  intro ys; induction ys with
                  | nil => intro k _ _ h; simp at h
                  | cons p rest ih =>
                      intro k u v h1 h2
                      cases rest with
                      | nil => cases k <;> simp at h2
                      | cons q' rest' =>
                          cases k with
                          | zero => simp at h1 h2; subst h1; subst h2; simp [listArcs]
                          | succ k' => exact Finset.mem_insert_of_mem (ih k' u v (by simpa using h1) (by simpa using h2))
                exact hf (pathOf j) b' _ _ (List.getElem?_eq_getElem hblt) hb
              exact F.no_in_gateS i _ hprev
      | succ a' ih =>
          intro b y ha hb
          cases b with
          | zero =>
              have hy : y = .gateS j := by
                have hh : (pathOf j).head? = some (.gateS j) := traceNodes_head F (F.arcs.card + 1) (.gateS j)
                cases hp : pathOf j with
                | nil => rw [hp] at hb; cases hb
                | cons u tl => rw [hp] at hb hh; simp at hb hh; exact hb.symm.trans hh
              subst hy
              have halt : a' < (pathOf i).length := by
                rcases List.getElem?_eq_some_iff.mp ha with ⟨h, _⟩; omega
              have hprev : ((pathOf i)[a'], .gateS j) ∈ F.arcs := by
                apply traceNodes_arcs_sub F _ _
                have hf : ∀ (ys : List (FNode V portCount)) (k : ℕ) (u v : FNode V portCount),
                    ys[k]? = some u → ys[k + 1]? = some v → (u, v) ∈ listArcs ys := by
                  intro ys; induction ys with
                  | nil => intro k _ _ h; simp at h
                  | cons p rest ih' =>
                      intro k u v h1 h2
                      cases rest with
                      | nil => cases k <;> simp at h2
                      | cons q' rest' =>
                          cases k with
                          | zero => simp at h1 h2; subst h1; subst h2; simp [listArcs]
                          | succ k' => exact Finset.mem_insert_of_mem (ih' k' u v (by simpa using h1) (by simpa using h2))
                exact hf (pathOf i) a' _ _ (List.getElem?_eq_getElem halt) ha
              exact F.no_in_gateS j _ hprev
          | succ b' =>
              have halt : a' < (pathOf i).length := by
                rcases List.getElem?_eq_some_iff.mp ha with ⟨h, _⟩; omega
              have hblt : b' < (pathOf j).length := by
                rcases List.getElem?_eq_some_iff.mp hb with ⟨h, _⟩; omega
              have hf : ∀ (ys : List (FNode V portCount)) (k : ℕ) (u v : FNode V portCount),
                  ys[k]? = some u → ys[k + 1]? = some v → (u, v) ∈ listArcs ys := by
                intro ys; induction ys with
                | nil => intro k _ _ h; simp at h
                | cons p rest ih' =>
                    intro k u v h1 h2
                    cases rest with
                    | nil => cases k <;> simp at h2
                    | cons q' rest' =>
                        cases k with
                        | zero => simp at h1 h2; subst h1; subst h2; simp [listArcs]
                        | succ k' => exact Finset.mem_insert_of_mem (ih' k' u v (by simpa using h1) (by simpa using h2))
              have hpa : ((pathOf i)[a'], y) ∈ F.arcs :=
                traceNodes_arcs_sub F _ _ (hf (pathOf i) a' _ _ (List.getElem?_eq_getElem halt) ha)
              have hpb : ((pathOf j)[b'], y) ∈ F.arcs :=
                traceNodes_arcs_sub F _ _ (hf (pathOf j) b' _ _ (List.getElem?_eq_getElem hblt) hb)
              have heq := F.in_arc_unique hpa hpb
              exact ih b' (pathOf i)[a'] (List.getElem?_eq_getElem halt)
                (by rw [List.getElem?_eq_getElem hblt, ← heq])
    rcases List.getElem_of_mem hxi with ⟨a, ha, hax⟩
    rcases List.getElem_of_mem hxj with ⟨b, hb, hbx⟩
    exact haux a b x (by rw [List.getElem?_eq_getElem ha, hax])
      (by rw [List.getElem?_eq_getElem hb, hbx])
  have htarget_inj : Function.Injective targetOf := by
    intro i j hij
    by_contra hne
    have hmi : FNode.gateT (targetOf i) ∈ pathOf i := List.mem_of_getLast? (htarget_spec i)
    have hmj : FNode.gateT (targetOf i) ∈ pathOf j := List.mem_of_getLast? (hij ▸ htarget_spec j)
    exact hpaths_disj i j hne _ hmi hmj
  let perm : Equiv.Perm (Fin portCount) := Equiv.ofBijective targetOf
    ((Finite.injective_iff_bijective).mp htarget_inj)
  have hconv_tail_aux : ∀ n : ℕ, ∀ (xs : List (FNode V portCount)), xs.length ≤ n →
      ∀ (v : V) (q : Fin portCount),
      listArcs (.vin v :: xs) ⊆ F.arcs →
      (.vin v :: xs).Nodup →
      (.vin v :: xs).getLast? = some (.gateT q) →
      ∃ t ∈ T q, ∃ w : G.Walk v t,
        w.IsPath ∧
        1 ≤ w.length ∧
        w.length ≤ (listArcs (.vin v :: xs)).card ∧
        (∀ z ∈ w.support, z ≠ t → z ∈ Ord ∧ FNode.vin z ∈ (.vin v :: xs)) := by
    intro n
    induction n with
    | zero =>
        intro xs hlen v q _ _ hlast
        cases xs with
        | nil => simp at hlast
        | cons _ _ => simp at hlen
    | succ m ih =>
        intro xs hlen v q hsub hnd hlast
        cases xs with
        | nil => simp at hlast
        | cons b rest =>
            have hvb : (.vin v, b) ∈ F.arcs := hsub (by simp [listArcs])
            have hb_eq : b = .vout v := F.out_vin_eq_vout hvb
            subst hb_eq
            have hvOrd : v ∈ Ord := (F.sub_base _ hvb).2
            cases rest with
            | nil => simp at hlast
            | cons c rest' =>
                have hvc : (.vout v, c) ∈ F.arcs := hsub (by simp [listArcs])
                have hcb := F.sub_base _ hvc
                cases c with
                | gateS _ => simp [BaseArc] at hcb
                | vout _ => simp [BaseArc] at hcb
                | gateT q' =>
                    have hrest'_nil : rest' = [] := by
                      cases rest' with
                      | nil => rfl
                      | cons d rest'' =>
                          exfalso
                          have hqd : (.gateT q', d) ∈ F.arcs := hsub (by simp [listArcs])
                          exact F.no_out_gateT q' d hqd
                    subst hrest'_nil
                    have hqeq : q' = q := Option.some.inj (by simpa using hlast)
                    subst hqeq
                    rcases hcb.2 with ⟨t, htT, hvt⟩
                    have hvt_ne : v ≠ t := G.ne_of_adj hvt
                    refine ⟨t, htT, .cons hvt .nil, ?_, le_refl 1, ?_, ?_⟩
                    · apply SimpleGraph.Walk.IsPath.mk'
                      simp [hvt_ne]
                    · simp [listArcs]
                    · intro z hz hzt
                      simp only [SimpleGraph.Walk.support_cons, SimpleGraph.Walk.support_nil,
                        List.mem_cons, List.not_mem_nil, or_false] at hz
                      rcases hz with rfl | rfl
                      · exact ⟨hvOrd, List.mem_cons_self⟩
                      · exact absurd rfl hzt
                | vin u =>
                    have huv : G.Adj v u := hcb.2.2
                    have hsub' : listArcs (.vin u :: rest') ⊆ F.arcs :=
                      Finset.Subset.trans (Finset.subset_insert _ _)
                        (Finset.Subset.trans (Finset.subset_insert _ _) hsub)
                    have hnd' : (.vin u :: rest').Nodup :=
                      (List.nodup_cons.mp (List.nodup_cons.mp hnd).2).2
                    have hlast' : (.vin u :: rest').getLast? = some (.gateT q) := by
                      simpa using hlast
                    have hlen' : rest'.length ≤ m := by simp at hlen; omega
                    rcases ih rest' hlen' u q hsub' hnd' hlast' with
                      ⟨t, htT, w, hw_path, hw_ge1, hw_le, hw_sup⟩
                    have hv_not_w : v ∉ w.support := by
                      intro hvm
                      by_cases hvt : v = t
                      · exact Finset.disjoint_left.mp (hT_disj_Ord q) (hvt ▸ htT) hvOrd
                      · have hvin_in : FNode.vin v ∈ (.vin u :: rest') := (hw_sup v hvm hvt).2
                        have hnot := (List.nodup_cons.mp hnd).1
                        exact hnot (List.mem_cons_of_mem _ hvin_in)
                    -- Show `(listArcs (.vin u :: rest')).card + 1 ≤ (listArcs (.vin v :: .vout v :: .vin u :: rest')).card`:
                    have hcard_step : (listArcs (.vin u :: rest')).card + 1 ≤
                        (listArcs (.vin v :: .vout v :: .vin u :: rest')).card := by
                      have hnot_in : (FNode.vin v, FNode.vout v) ∉ listArcs (.vin u :: rest') := by
                        intro hm
                        have hfst : ∀ ys : List (FNode V portCount), ∀ e ∈ listArcs ys, e.1 ∈ ys := by
                          intro ys; induction ys with
                          | nil => simp [listArcs]
                          | cons p tl ihtl =>
                              cases tl with
                              | nil => simp [listArcs]
                              | cons p2 tl' =>
                                  intro e he; simp only [listArcs, Finset.mem_insert] at he
                                  rcases he with rfl | he'
                                  · exact List.mem_cons_self
                                  · exact List.mem_cons_of_mem _ (ihtl e he')
                        have hv_in := hfst _ _ hm
                        exact (List.nodup_cons.mp hnd).1 (List.mem_cons_of_mem _ hv_in)
                      have hsub_ins : insert (FNode.vin v, FNode.vout v) (listArcs (.vin u :: rest')) ⊆
                          listArcs (.vin v :: .vout v :: .vin u :: rest') := by
                        intro e he
                        simp only [Finset.mem_insert] at he
                        simp only [listArcs, Finset.mem_insert]
                        rcases he with rfl | he'
                        · exact Or.inl rfl
                        · exact Or.inr (Or.inr he')
                      have hc1 := Finset.card_le_card hsub_ins
                      rw [Finset.card_insert_of_notMem hnot_in] at hc1
                      exact hc1
                    refine ⟨t, htT, .cons huv w, SimpleGraph.Walk.IsPath.cons hw_path hv_not_w,
                      by simp, by simp only [SimpleGraph.Walk.length_cons]; omega, ?_⟩
                    intro z hz hzt
                    simp only [SimpleGraph.Walk.support_cons, List.mem_cons] at hz
                    rcases hz with rfl | hzw
                    · exact ⟨hvOrd, List.mem_cons_self⟩
                    · rcases hw_sup z hzw hzt with ⟨hzO, hzM⟩
                      exact ⟨hzO, List.mem_cons_of_mem _ (List.mem_cons_of_mem _ hzM)⟩
  have hbuild : ∀ i : Fin portCount,
      ∃ s ∈ S i, ∃ t ∈ T (targetOf i), ∃ p : G.Walk s t,
        p.IsPath ∧ 2 ≤ p.length ∧ p.length ≤ (listArcs (pathOf i)).card ∧
        (∀ z ∈ p.support, z ≠ s → z ≠ t → z ∈ Ord ∧ FNode.vin z ∈ pathOf i) := by
    intro i
    rcases hallS i with ⟨y₀, hy₀⟩
    have hn : F.nextNode (.gateS i) = some y₀ := F.nextNode_eq_some hy₀
    have htr : pathOf i = .gateS i :: F.traceNodes F.arcs.card y₀ := by
      simp [pathOf, traceNodes, hn]
    have hy₀_base := F.sub_base _ hy₀
    cases y₀ with
    | gateS _ => simp [BaseArc] at hy₀_base
    | gateT _ => simp [BaseArc] at hy₀_base
    | vout _ => simp [BaseArc] at hy₀_base
    | vin v₀ =>
        rcases hy₀_base with ⟨hv₀Ord, s, hsS, hsv₀⟩
        have htail_head : (F.traceNodes F.arcs.card (.vin v₀)).head? = some (.vin v₀) :=
          traceNodes_head F _ _
        cases htail : F.traceNodes F.arcs.card (.vin v₀) with
        | nil => rw [htail] at htail_head; cases htail_head
        | cons a xs =>
            have ha : a = .vin v₀ := by rw [htail] at htail_head; exact Option.some.inj htail_head
            subst ha
            have hpi : pathOf i = .gateS i :: .vin v₀ :: xs := by rw [htr, htail]
            have hsub_all : listArcs (pathOf i) ⊆ F.arcs := traceNodes_arcs_sub F _ _
            have hsub' : listArcs (.vin v₀ :: xs) ⊆ F.arcs := by
              rw [hpi] at hsub_all
              exact Finset.Subset.trans (Finset.subset_insert _ _) hsub_all
            have hnd' : (.vin v₀ :: xs).Nodup := by
              have hnd := (hends i).1
              rw [hpi] at hnd; exact (List.nodup_cons.mp hnd).2
            have hlast' : (.vin v₀ :: xs).getLast? = some (.gateT (targetOf i)) := by
              have hl := htarget_spec i
              simpa [hpi] using hl
            rcases hconv_tail_aux xs.length xs (le_refl _) v₀ (targetOf i) hsub' hnd' hlast' with
              ⟨t, htT, w, hw_path, hw_ge1, hw_le, hw_sup⟩
            have hs_not_w : s ∉ w.support := by
              intro hsm
              by_cases hst : s = t
              · exact Finset.disjoint_left.mp (hS_disj_T i (targetOf i)) hsS (hst ▸ htT)
              · exact Finset.disjoint_left.mp (hS_disj_Ord i) hsS (hw_sup s hsm hst).1
            have hcard_first : (listArcs (.vin v₀ :: xs)).card + 1 ≤ (listArcs (pathOf i)).card := by
              rw [hpi, listArcs]
              have hnot : (FNode.gateS i, FNode.vin v₀) ∉ listArcs (.vin v₀ :: xs) := by
                intro hm
                have hfst : ∀ ys : List (FNode V portCount), ∀ e ∈ listArcs ys, e.1 ∈ ys := by
                  intro ys; induction ys with
                  | nil => simp [listArcs]
                  | cons p tl ihtl =>
                      cases tl with
                      | nil => simp [listArcs]
                      | cons p2 tl' =>
                          intro e he; simp only [listArcs, Finset.mem_insert] at he
                          rcases he with rfl | he'
                          · exact List.mem_cons_self
                          · exact List.mem_cons_of_mem _ (ihtl e he')
                have hmem := hfst _ _ hm
                have hnd := (hends i).1
                rw [hpi] at hnd
                exact (List.nodup_cons.mp hnd).1 hmem
              rw [Finset.card_insert_of_notMem hnot]
            refine ⟨s, hsS, t, htT, .cons hsv₀ w, SimpleGraph.Walk.IsPath.cons hw_path hs_not_w,
              by simp; omega, by simp only [SimpleGraph.Walk.length_cons]; omega, ?_⟩
            intro z hz hzs hzt
            simp only [SimpleGraph.Walk.support_cons, List.mem_cons] at hz
            rcases hz with rfl | hzw
            · exact absurd rfl hzs
            · rcases hw_sup z hzw hzt with ⟨hzO, hzM⟩
              exact ⟨hzO, by rw [hpi]; exact List.mem_cons_of_mem _ hzM⟩
  let sPt : Fin portCount → V := fun i => Classical.choose (hbuild i)
  let tPt : Fin portCount → V := fun i => Classical.choose (Classical.choose_spec (hbuild i)).2
  let paths : ∀ i : Fin portCount, G.Walk (sPt i) (tPt i) :=
    fun i => Classical.choose (Classical.choose_spec (Classical.choose_spec (hbuild i)).2).2
  have hsp : ∀ i : Fin portCount, sPt i ∈ S i ∧ tPt i ∈ T (targetOf i) ∧ (paths i).IsPath ∧
      2 ≤ (paths i).length ∧ (paths i).length ≤ (listArcs (pathOf i)).card ∧
      (∀ z ∈ (paths i).support, z ≠ sPt i → z ≠ tPt i → z ∈ Ord ∧ FNode.vin z ∈ pathOf i) := by
    intro i
    have h1 := Classical.choose_spec (hbuild i)
    have h2 := Classical.choose_spec h1.2
    have h3 := Classical.choose_spec h2.2
    exact ⟨h1.1, h2.1, h3⟩
  -- Arc sets `listArcs (pathOf i)` are pairwise disjoint and `⊆ F.arcs`!
  have harcs_disj : Set.PairwiseDisjoint (↑(Finset.univ : Finset (Fin portCount)) : Set (Fin portCount))
      (fun i => listArcs (pathOf i)) := by
    intro i _ j _ hij
    dsimp only [Function.onFun]
    rw [Finset.disjoint_left]
    intro e hei hej
    have hfst : ∀ ys : List (FNode V portCount), ∀ e' ∈ listArcs ys, e'.1 ∈ ys := by
      intro ys; induction ys with
      | nil => simp [listArcs]
      | cons p tl ihtl =>
          cases tl with
          | nil => simp [listArcs]
          | cons p2 tl' =>
              intro e' he'; simp only [listArcs, Finset.mem_insert] at he'
              rcases he' with rfl | he''
              · exact List.mem_cons_self
              · exact List.mem_cons_of_mem _ (ihtl e' he'')
    exact hpaths_disj i j hij e.1 (hfst _ _ hei) (hfst _ _ hej)
  refine ⟨perm, sPt, tPt, paths,
    fun i => (hsp i).1,
    fun i => (hsp i).2.1,
    fun i => (hsp i).2.2.1,
    fun i => (hsp i).2.2.2.1,
    fun i w hw hs ht => ((hsp i).2.2.2.2.2 w hw hs ht).1,
    ?_, ?_⟩
  · intro i j hij w hwOrd hwi hwj
    have hsi : w≠sPt i := fun h=>Finset.disjoint_left.mp (hS_disj_Ord i) (h.symm ▸ (hsp i).1) hwOrd
    have hti : w≠tPt i := fun h=>Finset.disjoint_left.mp (hT_disj_Ord (targetOf i)) (h.symm ▸ (hsp i).2.1) hwOrd
    have hsj : w≠sPt j := fun h=>Finset.disjoint_left.mp (hS_disj_Ord j) (h.symm ▸ (hsp j).1) hwOrd
    have htj : w≠tPt j := fun h=>Finset.disjoint_left.mp (hT_disj_Ord (targetOf j)) (h.symm ▸ (hsp j).2.1) hwOrd
    exact hpaths_disj i j hij (.vin w) ((hsp i).2.2.2.2.2 w hwi hsi hti).2 ((hsp j).2.2.2.2.2 w hwj hsj htj).2
  · calc ∑ i : Fin portCount, (paths i).length
        ≤ ∑ i : Fin portCount, (listArcs (pathOf i)).card := Finset.sum_le_sum (fun i _ => (hsp i).2.2.2.2.1)
      _ = (Finset.univ.biUnion (fun i : Fin portCount => listArcs (pathOf i))).card :=
          (Finset.card_biUnion harcs_disj).symm
      _ ≤ F.arcs.card := Finset.card_le_card (by
          intro e he
          rcases Finset.mem_biUnion.mp he with ⟨i, _, hei⟩
          exact traceNodes_arcs_sub F _ _ hei)

#print axioms extract_internally_disjoint_paths
end Flow01
end VivianPortFlow
