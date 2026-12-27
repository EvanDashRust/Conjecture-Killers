import ClarenceLean.ClarenceCoreDefs
import ClarenceLean.ClarenceChevalleyF2

/-!
# `CW-0`, `CW-1`, Linear Pocket Upgrades, Edge-Minimal Bounds & 2-Connectivity

Formalization of Clarence's sharp `F_2` Chevalley–Warning upgrades for Erdős Problem #64:
1. `cw0_weighted_bound`
2. `cw1_weighted_bound`
3. `cw1_paid_linear_bound`
4. `linear_minimum_requires_two_weak_contacts`
5. `linear_minimum_two_weak_pocket`
6. `edge_minimal_high_degree_bounds`
7. `minimal_two_defect_no_cut_vertex`
-/

namespace Clarence
open Finset SimpleGraph
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000

section CWDefs
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def m2Set (G : SimpleGraph V) (U : Finset V) : Finset V :=
  (Finset.univ \ U).filter (fun w => dIn G U w = 2)

noncomputable def mGe3Set (G : SimpleGraph V) (U : Finset V) : Finset V :=
  (Finset.univ \ U).filter (fun w => 3 ≤ dIn G U w)

private theorem m2Set_disjoint_mGe3Set (G : SimpleGraph V) (U : Finset V) :
    Disjoint (m2Set G U) (mGe3Set G U) := by
  rw [Finset.disjoint_left]
  intro w h2 h3
  have d2 := (Finset.mem_filter.mp h2).2
  have d3 := (Finset.mem_filter.mp h3).2
  omega

private theorem paid_univ_eq_union (G : SimpleGraph V) (U : Finset V) :
    paid G Finset.univ U = m2Set G U ∪ mGe3Set G U := by
  ext w
  simp only [paid, m2Set, mGe3Set, Finset.mem_union, Finset.mem_filter]
  constructor
  · rintro ⟨hw, hd⟩
    by_cases h : dIn G U w = 2
    · exact Or.inl ⟨hw, h⟩
    · exact Or.inr ⟨hw, by omega⟩
  · rintro (⟨hw, hd⟩ | ⟨hw, hd⟩) <;> exact ⟨hw, by omega⟩

private theorem m2Set_subset_weakContacts (G : SimpleGraph V) (U : Finset V) :
    m2Set G U ⊆ weakContacts G Finset.univ U := by
  intro w hw
  obtain ⟨hmem, hd⟩ := Finset.mem_filter.mp hw
  exact Finset.mem_filter.mpr ⟨hmem, by omega, by omega⟩

private theorem dIn_univ_eq_degree (G : SimpleGraph V) (v : V) :
    dIn G Finset.univ v = G.degree v := by
  unfold dIn
  rw [← SimpleGraph.neighborFinset_eq_filter, SimpleGraph.card_neighborFinset_eq_degree]

private theorem no4_of_noDyadic (G : SimpleGraph V) (hNo : NoDyadic G) :
    ¬HasSimpleCycleOfLen G 4 :=
  fun h => hNo ⟨2, by decide, h⟩

/-- Variable index type for the `F_2` Chevalley–Warning system:
1 variable per vertex in `m2Set G U` and 2 variables per vertex in `mGe3Set G U`. -/
private abbrev CWVar (G : SimpleGraph V) (U : Finset V) :=
  ↥(m2Set G U) ⊕ (↥(mGe3Set G U) × Bool)

private theorem card_CWVar (G : SimpleGraph V) (U : Finset V) :
    Fintype.card (CWVar G U) = (m2Set G U).card + 2 * (mGe3Set G U).card := by
  rw [Fintype.card_sum, Fintype.card_prod, Fintype.card_bool,
      Fintype.card_coe, Fintype.card_coe]
  omega

/-- Pick two distinct neighbors in `U` for a vertex in `m2Set G U`. -/
private noncomputable def pick2 (G : SimpleGraph V) (U : Finset V) (w : ↥(m2Set G U)) :
    { p : V × V // p.1 ∈ U ∧ p.2 ∈ U ∧ p.1 ≠ p.2 ∧ G.Adj w.val p.1 ∧ G.Adj w.val p.2 } := by
  have hd : (U.filter (fun u => G.Adj w.val u)).card = 2 := (Finset.mem_filter.mp w.property).2
  have hex : ∃ a b : V, a ∈ U ∧ b ∈ U ∧ a ≠ b ∧ G.Adj w.val a ∧ G.Adj w.val b := by
    obtain ⟨a, b, hab, heq⟩ := Finset.card_eq_two.mp hd
    have ha : a ∈ U.filter (fun u => G.Adj w.val u) := by rw [heq]; simp
    have hb : b ∈ U.filter (fun u => G.Adj w.val u) := by rw [heq]; simp
    exact ⟨a, b, (Finset.mem_filter.mp ha).1, (Finset.mem_filter.mp hb).1,
      hab, (Finset.mem_filter.mp ha).2, (Finset.mem_filter.mp hb).2⟩
  exact ⟨(Classical.choose hex, Classical.choose (Classical.choose_spec hex)),
    Classical.choose_spec (Classical.choose_spec hex)⟩

/-- Pick three pairwise distinct neighbors in `U` for a vertex in `mGe3Set G U`. -/
private noncomputable def pick3 (G : SimpleGraph V) (U : Finset V) (w : ↥(mGe3Set G U)) :
    { t : V × V × V //
      t.1 ∈ U ∧ t.2.1 ∈ U ∧ t.2.2 ∈ U ∧
      t.1 ≠ t.2.1 ∧ t.1 ≠ t.2.2 ∧ t.2.1 ≠ t.2.2 ∧
      G.Adj w.val t.1 ∧ G.Adj w.val t.2.1 ∧ G.Adj w.val t.2.2 } := by
  have hd : 2 < (U.filter (fun u => G.Adj w.val u)).card := by
    have := (Finset.mem_filter.mp w.property).2
    change 3 ≤ (U.filter (fun u => G.Adj w.val u)).card at this
    omega
  have hex : ∃ a b c : V,
      a ∈ U ∧ b ∈ U ∧ c ∈ U ∧ a ≠ b ∧ a ≠ c ∧ b ≠ c ∧
      G.Adj w.val a ∧ G.Adj w.val b ∧ G.Adj w.val c := by
    obtain ⟨a, ha, b, hb, c, hc, hab, hac, hbc⟩ := Finset.two_lt_card.mp hd
    exact ⟨a, b, c,
      (Finset.mem_filter.mp ha).1, (Finset.mem_filter.mp hb).1, (Finset.mem_filter.mp hc).1,
      hab, hac, hbc,
      (Finset.mem_filter.mp ha).2, (Finset.mem_filter.mp hb).2, (Finset.mem_filter.mp hc).2⟩
  let a := Classical.choose hex
  have ha := Classical.choose_spec hex
  let b := Classical.choose ha
  have hb := Classical.choose_spec ha
  let c := Classical.choose hb
  exact ⟨(a, b, c), Classical.choose_spec hb⟩

/-- Core Chevalley–Warning lifting lemma: whenever `2 * |S| < m2 + 2 * mGe3`
inside a `C_4`-free graph `G`, there exists a nonempty active subset `A0 ⊆ U`
and a simple graph `K0` on `A0` embedded as an exact two-subdivision in `G`
such that every vertex in `A0` has degree ≥ 1 and every vertex in `A0 ∩ S`
has degree ≥ 3. -/
private theorem cw_nonzero_graph (G : SimpleGraph V) (U S : Finset V)
    (hNo4 : ¬HasSimpleCycleOfLen G 4)
    (hgt : 2 * S.card < (m2Set G U).card + 2 * (mGe3Set G U).card) :
    ∃ (A0 : Finset V) (K0 : SimpleGraph A0),
      A0.Nonempty ∧ A0 ⊆ U ∧
      Nonempty (TwoSubdivision K0 G) ∧
      (∀ u : A0, 1 ≤ K0.degree u) ∧
      (∀ u : A0, u.val ∈ S → 3 ≤ K0.degree u) := by
  classical
  let M2 := m2Set G U
  let M3 := mGe3Set G U
  let R := M2 ∪ M3
  have hdis : Disjoint M2 M3 := m2Set_disjoint_mGe3Set G U
  let n := M2.card + 2 * M3.card
  let eVar : CWVar G U ≃ Fin n :=
    (Fintype.equivFin (CWVar G U)).trans (finCongr (card_CWVar G U))
  let varPoly : CWVar G U → Poly n := fun i => [{eVar i}]
  have hdegVar : ∀ i, degLe 1 (varPoly i) := by
    intro i T hT
    simp [varPoly] at hT
    subst hT
    simp
  have hevalVar : ∀ x i, evalPoly x (varPoly i) = x (eVar i) := by
    intro x i
    simp [evalPoly, varPoly, evalMono]
  let incPoly : V → V → Poly n := fun w u =>
    if hw2 : w ∈ M2 then
      let p := pick2 G U ⟨w, hw2⟩
      if u = p.val.1 ∨ u = p.val.2 then varPoly (Sum.inl ⟨w, hw2⟩) else polyZero
    else if hw3 : w ∈ M3 then
      let t := pick3 G U ⟨w, hw3⟩
      let pa := varPoly (Sum.inr (⟨w, hw3⟩, false))
      let pb := varPoly (Sum.inr (⟨w, hw3⟩, true))
      if u = t.val.1 then pa
      else if u = t.val.2.1 then pb
      else if u = t.val.2.2 then polyAdd pa pb
      else polyZero
    else polyZero
  have hdegInc : ∀ w u, degLe 1 (incPoly w u) := by
    intro w u
    dsimp only [incPoly]
    split_ifs
    · exact hdegVar _
    · exact degLe_polyZero
    · exact hdegVar _
    · exact hdegVar _
    · exact degLe_polyAdd (hdegVar _) (hdegVar _)
    · exact degLe_polyZero
    · exact degLe_polyZero
  have hzeroInc : ∀ w u, evalPoly (fun _ => 0) (incPoly w u) = 0 := by
    intro w u
    dsimp only [incPoly]
    split_ifs <;> simp [hevalVar]
  let Rlist : List V := R.toList
  have hRnodup : Rlist.Nodup := Finset.nodup_toList R
  let eS' : Fin S.card ≃ ↥S := (finCongr (Fintype.card_coe S).symm).trans
    (Fintype.equivFin ↥S).symm
  let LOf : V → List (Poly n) := fun u => Rlist.map (fun w => incPoly w u)
  let Q : Fin S.card → Poly n := fun idx => polyE1AddE2 (LOf (eS' idx).val)
  have hdegQ : ∀ idx, degLe 2 (Q idx) := by
    intro idx
    apply degLe_polyE1AddE2
    intro p hp
    obtain ⟨w, _, rfl⟩ := List.mem_map.mp hp
    exact hdegInc w _
  have hzeroQ : ∀ idx, evalPoly (fun _ => 0) (Q idx) = 0 := by
    intro idx
    apply evalPoly_polyE1AddE2_zero
    intro p hp
    obtain ⟨w, _, rfl⟩ := List.mem_map.mp hp
    exact hzeroInc w _
  have hsumLt : (∑ _idx : Fin S.card, (2 : Nat)) < n := by
    have hs : (∑ _idx : Fin S.card, (2 : Nat)) = 2 * S.card := by
      simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin, Nat.mul_comm]
    rw [hs]
    exact hgt
  obtain ⟨x, hxNe, hxZero⟩ := chevalley_warning_f2 n S.card Q (fun _ => 2) hdegQ hsumLt hzeroQ
  let on : V → V → Prop := fun w u => evalPoly x (incPoly w u) = 1
  -- (P1) Every active incidence connects w ∈ R to an adjacent vertex in U.
  have hP1 : ∀ w u, on w u → w ∈ R ∧ u ∈ U ∧ G.Adj w u := by
    intro w u hwu
    dsimp only [on, incPoly] at hwu
    by_cases hw2 : w ∈ M2
    · simp only [hw2, dite_true] at hwu
      split_ifs at hwu with hu
      · obtain ⟨hu1, hu2, _, ha1, ha2⟩ := (pick2 G U ⟨w, hw2⟩).property
        rcases hu with rfl | rfl
        · exact ⟨Finset.mem_union_left M3 hw2, hu1, ha1⟩
        · exact ⟨Finset.mem_union_left M3 hw2, hu2, ha2⟩
      · simp at hwu
    · by_cases hw3 : w ∈ M3
      · simp only [hw2, dite_false, hw3, dite_true] at hwu
        obtain ⟨hu1, hu2, hu3, _, _, _, ha1, ha2, ha3⟩ := (pick3 G U ⟨w, hw3⟩).property
        split_ifs at hwu with h1 h2 h3
        · subst h1; exact ⟨Finset.mem_union_right M2 hw3, hu1, ha1⟩
        · subst h2; exact ⟨Finset.mem_union_right M2 hw3, hu2, ha2⟩
        · subst h3; exact ⟨Finset.mem_union_right M2 hw3, hu3, ha3⟩
        · simp at hwu
      · simp only [hw2, dite_false, hw3, dite_false, evalPoly_polyZero] at hwu
        exact absurd hwu (by decide : (0 : ZMod 2) ≠ 1)
  -- (P2) Every active w ∈ R selects exactly two distinct vertices in U.
  have hP2 : ∀ w ∈ R, (∃ u, on w u) →
      ∃ u1 u2 : V, u1 ≠ u2 ∧ ∀ u : V, on w u ↔ (u = u1 ∨ u = u2) := by
    intro w hw ⟨u0, hu0⟩
    by_cases hw2 : w ∈ M2
    · let p := pick2 G U ⟨w, hw2⟩
      have hne : p.val.1 ≠ p.val.2 := p.property.2.2.1
      have hval : x (eVar (Sum.inl ⟨w, hw2⟩)) = 1 := by
        dsimp only [on, incPoly] at hu0
        simp only [hw2, dite_true] at hu0
        split_ifs at hu0
        · simpa [hevalVar] using hu0
        · simp at hu0
      refine ⟨p.val.1, p.val.2, hne, fun u => ?_⟩
      dsimp only [on, incPoly]
      simp only [hw2, dite_true]
      by_cases hu : u = p.val.1 ∨ u = p.val.2
      · rw [if_pos hu, hevalVar, hval]; exact ⟨fun _ => hu, fun _ => rfl⟩
      · rw [if_neg hu, evalPoly_polyZero]
        exact ⟨fun h => absurd h (by decide : (0 : ZMod 2) ≠ 1), fun h => absurd h hu⟩
    · have hw3 : w ∈ M3 := by
        rcases Finset.mem_union.mp hw with h | h
        · exact absurd h hw2
        · exact h
      let t := pick3 G U ⟨w, hw3⟩
      obtain ⟨_, _, _, h12, h13, h23, _, _, _⟩ := t.property
      let a : ZMod 2 := x (eVar (Sum.inr (⟨w, hw3⟩, false)))
      let b : ZMod 2 := x (eVar (Sum.inr (⟨w, hw3⟩, true)))
      have hon_iff : ∀ u, on w u ↔
          (u = t.val.1 ∧ a = 1) ∨
          (u = t.val.2.1 ∧ b = 1) ∨
          (u = t.val.2.2 ∧ a + b = 1) := by
        intro u
        dsimp only [on, incPoly]
        simp only [hw2, dite_false, hw3, dite_true]
        by_cases h1 : u = t.val.1
        · subst h1
          rw [if_pos rfl, hevalVar]
          constructor
          · intro h; exact Or.inl ⟨rfl, h⟩
          · rintro (⟨_, h⟩ | ⟨h, _⟩ | ⟨h, _⟩)
            · exact h
            · exact absurd h h12
            · exact absurd h h13
        · rw [if_neg h1]
          by_cases h2 : u = t.val.2.1
          · subst h2
            rw [if_pos rfl, hevalVar]
            constructor
            · intro h; exact Or.inr (Or.inl ⟨rfl, h⟩)
            · rintro (⟨h, _⟩ | ⟨_, h⟩ | ⟨h, _⟩)
              · exact absurd h h1
              · exact h
              · exact absurd h h23
          · rw [if_neg h2]
            by_cases h3 : u = t.val.2.2
            · subst h3
              rw [if_pos rfl, evalPoly_polyAdd, hevalVar, hevalVar]
              constructor
              · intro h; exact Or.inr (Or.inr ⟨rfl, h⟩)
              · rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨_, h⟩)
                · exact absurd h h1
                · exact absurd h h2
                · exact h
            · rw [if_neg h3, evalPoly_polyZero]
              constructor
              · intro h; exact absurd h (by decide : (0 : ZMod 2) ≠ 1)
              · rintro (⟨h, _⟩ | ⟨h, _⟩ | ⟨h, _⟩)
                · exact absurd h h1
                · exact absurd h h2
                · exact absurd h h3
      rcases zmod2_eq_zero_or_one a with ha | ha <;> rcases zmod2_eq_zero_or_one b with hb | hb
      · exfalso
        have := (hon_iff u0).mp hu0
        rw [ha, hb] at this
        have h00 : (0 : ZMod 2) + 0 = 0 := by decide
        have h01 : (0 : ZMod 2) ≠ 1 := by decide
        simp [h00, h01] at this
      · refine ⟨t.val.2.1, t.val.2.2, h23, fun u => ?_⟩
        rw [hon_iff u, ha, hb]
        have h01 : (0 : ZMod 2) + 1 = 1 := by decide
        have h0ne1 : (0 : ZMod 2) ≠ 1 := by decide
        simp [h01, h0ne1]
      · refine ⟨t.val.1, t.val.2.2, h13, fun u => ?_⟩
        rw [hon_iff u, ha, hb]
        have h10 : (1 : ZMod 2) + 0 = 1 := by decide
        have h0ne1 : (0 : ZMod 2) ≠ 1 := by decide
        simp [h10, h0ne1]
      · refine ⟨t.val.1, t.val.2.1, h12, fun u => ?_⟩
        rw [hon_iff u, ha, hb]
        have h11 : (1 : ZMod 2) + 1 = 0 := by decide
        have h0ne1 : (0 : ZMod 2) ≠ 1 := by decide
        simp [h11, h0ne1]
  -- (P3) Nonzero x yields at least one active incidence.
  have hP3 : ∃ w ∈ R, ∃ u : V, on w u := by
    have ⟨j, hj⟩ : ∃ j : Fin n, x j ≠ 0 := by
      by_contra h
      push Not at h
      exact hxNe (funext h)
    have hj1 : x j = 1 := (zmod2_eq_zero_or_one (x j)).resolve_left hj
    have ⟨i, hi⟩ : ∃ i : CWVar G U, x (eVar i) = 1 := ⟨eVar.symm j, by simpa using hj1⟩
    cases i with
    | inl w =>
      refine ⟨w.val, Finset.mem_union_left M3 w.property, (pick2 G U w).val.1, ?_⟩
      dsimp only [on, incPoly]
      rw [dif_pos w.property, if_pos (Or.inl rfl), hevalVar]
      exact hi
    | inr p =>
      rcases p with ⟨w, flag⟩
      have hw2 : w.val ∉ M2 := Finset.disjoint_right.mp hdis w.property
      let t := pick3 G U w
      cases flag
      · refine ⟨w.val, Finset.mem_union_right M2 w.property, t.val.1, ?_⟩
        dsimp only [on, incPoly]
        rw [dif_neg hw2, dif_pos w.property, if_pos rfl, hevalVar]
        exact hi
      · refine ⟨w.val, Finset.mem_union_right M2 w.property, t.val.2.1, ?_⟩
        dsimp only [on, incPoly]
        have hne : t.val.2.1 ≠ t.val.1 := t.property.2.2.2.1.symm
        rw [dif_neg hw2, dif_pos w.property, if_neg hne, if_pos rfl, hevalVar]
        exact hi
  -- (P4) By C_4-freeness, two distinct active vertices cannot share a pair in U.
  have hP4 : ∀ {w1 w2 a b : V}, w1 ∈ R → w2 ∈ R → a ≠ b →
      on w1 a → on w1 b → on w2 a → on w2 b → w1 = w2 := by
    intro w1 w2 a b hw1 hw2 hab h1a h1b h2a h2b
    by_contra hne
    obtain ⟨_, haU, hwa1⟩ := hP1 w1 a h1a
    obtain ⟨_, hbU, hwb1⟩ := hP1 w1 b h1b
    obtain ⟨_, _, hwa2⟩ := hP1 w2 a h2a
    obtain ⟨_, _, hwb2⟩ := hP1 w2 b h2b
    have hnot1 : w1 ∉ U := by
      rcases Finset.mem_union.mp hw1 with h | h <;>
        exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp h).1).2
    have hnot2 : w2 ∉ U := by
      rcases Finset.mem_union.mp hw2 with h | h <;>
        exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp h).1).2
    exact no_four_common_pairs G hNo4 U haU hbU hnot1 hnot2 hab hne hwa1 hwb1 hwa2 hwb2
  -- Build active branch set A0 and quotient simple graph K0.
  let A0 : Finset V := U.filter (fun u => ∃ w ∈ R, on w u)
  have hA0sub : A0 ⊆ U := Finset.filter_subset _ _
  have hA0ne : A0.Nonempty := by
    obtain ⟨w, hw, u, hwu⟩ := hP3
    exact ⟨u, Finset.mem_filter.mpr ⟨(hP1 w u hwu).2.1, ⟨w, hw, hwu⟩⟩⟩
  let K0 : SimpleGraph A0 :=
    { Adj := fun a b => a.val ≠ b.val ∧ ∃ w ∈ R, on w a.val ∧ on w b.val
      symm := ⟨fun _ _ ⟨hne, w, hw, ha, hb⟩ => ⟨hne.symm, w, hw, hb, ha⟩⟩
      loopless := ⟨fun _ ⟨hne, _⟩ => hne rfl⟩ }
  -- Construct exact TwoSubdivision K0 G.
  let isMidOf : Sym2 A0 → V → Prop := fun e w =>
    w ∈ R ∧ ∃ a b : A0, e = s(a, b) ∧ a ≠ b ∧ on w a.val ∧ on w b.val
  have hexMid : ∀ e ∈ K0.edgeSet, ∃ w, isMidOf e w := by
    intro e he
    induction e using Sym2.ind with
    | _ a b =>
      change K0.Adj a b at he
      obtain ⟨hne, w, hw, ha, hb⟩ := he
      exact ⟨w, hw, a, b, rfl, fun h => hne (congrArg Subtype.val h), ha, hb⟩
  let midFn : Sym2 A0 → V := fun e =>
    if he : e ∈ K0.edgeSet then Classical.choose (hexMid e he)
    else (Classical.choose hP3)
  have hmidSpec : ∀ {e : Sym2 A0} (he : e ∈ K0.edgeSet), isMidOf e (midFn e) := by
    intro e he
    simp only [midFn, he, dite_true]
    exact Classical.choose_spec (hexMid e he)
  have hmidEq : ∀ {a b : A0} {w : V}, K0.Adj a b → w ∈ R → on w a.val → on w b.val →
      midFn s(a, b) = w := by
    intro a b w hadj hw ha hb
    have hspec := hmidSpec (e := s(a, b)) hadj
    obtain ⟨hw', c, d, heq, hcd, hc, hd⟩ := hspec
    have hpair := Sym2.eq_iff.mp heq
    rcases hpair with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact hP4 hw' hw hadj.1 hc hd ha hb
    · exact hP4 hw' hw hadj.1 hd hc ha hb
  let sub : TwoSubdivision K0 G :=
    { branch := ⟨Subtype.val, Subtype.val_injective⟩
      mid := midFn
      adjLeft := fun {a b} hab => by
        have ⟨_, w, hw, ha, hb⟩ := hab
        rw [hmidEq hab hw ha hb]
        exact (hP1 w a.val ha).2.2.symm
      adjRight := fun {a b} hab => by
        have ⟨_, w, hw, ha, hb⟩ := hab
        rw [hmidEq hab hw ha hb]
        exact (hP1 w b.val hb).2.2
      separate := fun {a e} he heq => by
        have hwR := (hmidSpec he).1
        have hnotU : midFn e ∉ U := by
          rcases Finset.mem_union.mp hwR with h | h <;>
            exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp h).1).2
        exact hnotU (heq ▸ hA0sub a.property)
      uniqueMid := fun {e e'} he he' hme => by
        obtain ⟨hw, a, b, hre, hab, ha, hb⟩ := hmidSpec he
        obtain ⟨hw', c, d, hre', hcd, hc, hd⟩ := hmidSpec he'
        rw [hme] at hw ha hb
        obtain ⟨u1, u2, _, hiff⟩ := hP2 (midFn e') hw' ⟨a.val, ha⟩
        have h1 : a.val = u1 ∨ a.val = u2 := (hiff a.val).mp ha
        have h2 : b.val = u1 ∨ b.val = u2 := (hiff b.val).mp hb
        have h3 : c.val = u1 ∨ c.val = u2 := (hiff c.val).mp hc
        have h4 : d.val = u1 ∨ d.val = u2 := (hiff d.val).mp hd
        have habv : a.val ≠ b.val := fun h => hab (Subtype.ext h)
        have hcdv : c.val ≠ d.val := fun h => hcd (Subtype.ext h)
        rw [hre, hre']
        apply Sym2.eq_iff.mpr
        rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2
        · exact absurd (h1.trans h2.symm) habv
        · rcases h3 with h3 | h3 <;> rcases h4 with h4 | h4
          · exact absurd (h3.trans h4.symm) hcdv
          · exact Or.inl ⟨Subtype.ext (h1.trans h3.symm), Subtype.ext (h2.trans h4.symm)⟩
          · exact Or.inr ⟨Subtype.ext (h1.trans h4.symm), Subtype.ext (h2.trans h3.symm)⟩
          · exact absurd (h3.trans h4.symm) hcdv
        · rcases h3 with h3 | h3 <;> rcases h4 with h4 | h4
          · exact absurd (h3.trans h4.symm) hcdv
          · exact Or.inr ⟨Subtype.ext (h1.trans h4.symm), Subtype.ext (h2.trans h3.symm)⟩
          · exact Or.inl ⟨Subtype.ext (h1.trans h3.symm), Subtype.ext (h2.trans h4.symm)⟩
          · exact absurd (h3.trans h4.symm) hcdv
        · exact absurd (h1.trans h2.symm) habv }
  -- Degree of each u : A0 in K0 equals |{w ∈ R | on w u.val}|.
  have hdegEq : ∀ u : A0, K0.degree u = (R.filter (fun w => on w u.val)).card := by
    intro u
    rw [← SimpleGraph.card_neighborFinset_eq_degree]
    symm
    have hother : ∀ w ∈ R.filter (fun w => on w u.val),
        ∃ v : A0, v.val ≠ u.val ∧ on w v.val := by
      intro w hw
      obtain ⟨hwR, hwu⟩ := Finset.mem_filter.mp hw
      obtain ⟨u1, u2, h12, hiff⟩ := hP2 w hwR ⟨u.val, hwu⟩
      rcases (hiff u.val).mp hwu with h1 | h2
      · have h2on : on w u2 := (hiff u2).mpr (Or.inr rfl)
        have h2U : u2 ∈ U := (hP1 w u2 h2on).2.1
        exact ⟨⟨u2, Finset.mem_filter.mpr ⟨h2U, ⟨w, hwR, h2on⟩⟩⟩,
          fun he => h12 (h1.symm.trans he.symm), h2on⟩
      · have h1on : on w u1 := (hiff u1).mpr (Or.inl rfl)
        have h1U : u1 ∈ U := (hP1 w u1 h1on).2.1
        exact ⟨⟨u1, Finset.mem_filter.mpr ⟨h1U, ⟨w, hwR, h1on⟩⟩⟩,
          fun he => h12 (he.trans h2), h1on⟩
    let mate : V → A0 := fun w =>
      if hw : w ∈ R.filter (fun w => on w u.val) then Classical.choose (hother w hw) else u
    apply Finset.card_bij (fun w _ => mate w)
    · intro w hw
      obtain ⟨hwR, hwu⟩ := Finset.mem_filter.mp hw
      have hspec : (mate w).val ≠ u.val ∧ on w (mate w).val := by
        simp only [mate, hw, dite_true]
        exact Classical.choose_spec (hother w hw)
      exact (K0.mem_neighborFinset _ _).mpr ⟨hspec.1.symm, w, hwR, hwu, hspec.2⟩
    · intro w1 hw1 w2 hw2 heq
      obtain ⟨hw1R, h1u⟩ := Finset.mem_filter.mp hw1
      obtain ⟨hw2R, h2u⟩ := Finset.mem_filter.mp hw2
      have hs1 : (mate w1).val ≠ u.val ∧ on w1 (mate w1).val := by
        simp only [mate, hw1, dite_true]
        exact Classical.choose_spec (hother w1 hw1)
      have hs2 : (mate w2).val ≠ u.val ∧ on w2 (mate w2).val := by
        simp only [mate, hw2, dite_true]
        exact Classical.choose_spec (hother w2 hw2)
      rw [← heq] at hs2
      exact hP4 hw1R hw2R hs1.1.symm h1u hs1.2 h2u hs2.2
    · intro v hv
      obtain ⟨huv, w, hwR, hwu, hwv⟩ := (K0.mem_neighborFinset _ _).mp hv
      have hw : w ∈ R.filter (fun w => on w u.val) := Finset.mem_filter.mpr ⟨hwR, hwu⟩
      refine ⟨w, hw, ?_⟩
      have hspec : (mate w).val ≠ u.val ∧ on w (mate w).val := by
        simp only [mate, hw, dite_true]
        exact Classical.choose_spec (hother w hw)
      obtain ⟨u1, u2, _, hiff⟩ := hP2 w hwR ⟨u.val, hwu⟩
      have hu := (hiff u.val).mp hwu
      have hvv := (hiff v.val).mp hwv
      have hm := (hiff (mate w).val).mp hspec.2
      apply Subtype.ext
      rcases hu with hu | hu <;> rcases hvv with hvv | hvv <;> rcases hm with hm | hm
      · exact absurd (hu.trans hvv.symm) huv
      · exact absurd (hu.trans hvv.symm) huv
      · exact absurd (hm.trans hu.symm) hspec.1
      · exact hm.trans hvv.symm
      · exact hm.trans hvv.symm
      · exact absurd (hm.trans hu.symm) hspec.1
      · exact absurd (hu.trans hvv.symm) huv
      · exact absurd (hu.trans hvv.symm) huv
  have hcountEq : ∀ u : V,
      ((LOf u).map (evalPoly x)).count 1 = (R.filter (fun w => on w u)).card := by
    intro u
    have h1 : (LOf u).map (evalPoly x) = Rlist.map (fun w => evalPoly x (incPoly w u)) := by
      simp [LOf, List.map_map, Function.comp]
    rw [h1]
    have h2 : (Rlist.map (fun w => evalPoly x (incPoly w u))).count 1 =
        (Rlist.filter (fun w => decide (on w u))).length := by
      induction Rlist with
      | nil => simp
      | cons w ws ih =>
        simp only [List.map_cons, List.filter_cons]
        by_cases hwu : on w u
        · have he : evalPoly x (incPoly w u) = 1 := hwu
          have hd : decide (on w u) = true := decide_eq_true hwu
          rw [hd, ite_eq_left_iff.mpr (fun h => absurd rfl h), List.length_cons, ← ih]
          rw [he, List.count_cons_self]
        · have hne : evalPoly x (incPoly w u) ≠ 1 := hwu
          have hd : decide (on w u) = false := decide_eq_false hwu
          rw [hd, ite_eq_right_iff.mpr (by intro h; cases h), ← ih, List.count_cons_of_ne hne]
    rw [h2]
    have hnod : (Rlist.filter (fun w => decide (on w u))).Nodup := hRnodup.filter _
    rw [← List.toFinset_card_of_nodup hnod]
    congr 1
    ext w
    simp [Rlist, on]
  have hdegPos : ∀ u : A0, 1 ≤ K0.degree u := by
    intro u
    rw [hdegEq u]
    obtain ⟨w, hwR, hwu⟩ := (Finset.mem_filter.mp u.property).2
    exact Finset.card_pos.mpr ⟨w, Finset.mem_filter.mpr ⟨hwR, hwu⟩⟩
  have hdeg3 : ∀ u : A0, u.val ∈ S → 3 ≤ K0.degree u := by
    intro u huS
    let idx : Fin S.card := eS'.symm ⟨u.val, huS⟩
    have hval : (eS' idx).val = u.val := by simp [idx]
    have hqz : evalPoly x (Q idx) = 0 := hxZero idx
    dsimp only [Q] at hqz
    rw [hval, evalPoly_polyE1AddE2] at hqz
    have hor := quad_deg_zero_imp _ hqz
    rw [hcountEq u.val, ← hdegEq u] at hor
    have hpos := hdegPos u
    omega
  exact ⟨A0, K0, hA0ne, hA0sub, ⟨sub⟩,
    fun u => by convert hdegPos u,
    fun u hu => by convert hdeg3 u hu⟩

/-! ## Theorem 1: `CW-0` (Zero-Free-Column Bound) -/

theorem cw0_weighted_bound {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (U : Finset V)
    (hU : U.card < Fintype.card V)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    (m2Set G U).card + 2 * (mGe3Set G U).card ≤ 2 * U.card := by
  by_contra hgt
  push Not at hgt
  obtain ⟨A0, K0, hA0ne, hA0sub, ⟨sub⟩, _, hdeg3⟩ :=
    cw_nonzero_graph G U U (no4_of_noDyadic G hNo) hgt
  have hKNo : NoDyadic K0 := sub.noDyadic_of_host hNo
  have hpos : 0 < Fintype.card A0 := by
    rw [Fintype.card_coe]; exact Finset.card_pos.mpr hA0ne
  have hsmall : Fintype.card A0 < Fintype.card V := by
    rw [Fintype.card_coe]
    exact (Finset.card_le_card hA0sub).trans_lt hU
  exact no_smaller_on_any_type hMin hpos hsmall K0 hKNo (fun u => hdeg3 u (hA0sub u.property))

/-! ## Theorem 2: `CW-1` (One-Free-Column Bound) -/

theorem cw1_weighted_bound {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (U : Finset V)
    (hU : U.Nonempty)
    (hsize : 2 * U.card - 1 < Fintype.card V)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    (m2Set G U).card + 2 * (mGe3Set G U).card ≤ 2 * U.card - 2 := by
  classical
  by_contra hgt
  push Not at hgt
  obtain ⟨u1, hu1⟩ := hU
  let S := U.erase u1
  have hScard : S.card = U.card - 1 := Finset.card_erase_of_mem hu1
  have hUpos : 1 ≤ U.card := Finset.card_pos.mpr ⟨u1, hu1⟩
  have hgtS : 2 * S.card < (m2Set G U).card + 2 * (mGe3Set G U).card := by omega
  obtain ⟨A0, K0, hA0ne, hA0sub, ⟨sub⟩, hdegPos, hdeg3⟩ :=
    cw_nonzero_graph G U S (no4_of_noDyadic G hNo) hgtS
  have hKNo : NoDyadic K0 := sub.noDyadic_of_host hNo
  have hA0le : A0.card ≤ U.card := Finset.card_le_card hA0sub
  have hA0card : Fintype.card A0 = A0.card := Fintype.card_coe A0
  have hA0pos : 0 < A0.card := Finset.card_pos.mpr hA0ne
  have hothers : ∀ u : A0, u.val ≠ u1 → 3 ≤ K0.degree u :=
    fun u hne => hdeg3 u (Finset.mem_erase.mpr ⟨hne, hA0sub u.property⟩)
  by_cases hmem : u1 ∈ A0
  · let q : A0 := ⟨u1, hmem⟩
    by_cases hq3 : 3 ≤ K0.degree q
    · have hall : ∀ u : A0, 3 ≤ K0.degree u := by
        intro u
        by_cases he : u.val = u1
        · have : u = q := Subtype.ext he
          rwa [this]
        · exact hothers u he
      exact no_smaller_on_any_type hMin (by omega) (by omega) K0 hKNo hall
    · by_cases hq2 : 2 ≤ K0.degree q
      · have hqothers : ∀ w : A0, w ≠ q → 3 ≤ K0.degree w :=
          fun w hw => hothers w (fun h => hw (Subtype.ext h))
        obtain ⟨n, hn, hnEq, J, hJ, hJN⟩ := one_defect_wedge K0 q hq2 hqothers hKNo
        exact hMin n hn (by omega) J hJ hJN
      · have hq1 : K0.degree q = 1 := by
          have := hdegPos q
          omega
        have hbK : bDef K0 Finset.univ ≤ 2 := by
          unfold bDef
          have hs := Finset.sum_erase_add (s := (Finset.univ : Finset A0))
            (f := fun u => 3 - dIn K0 Finset.univ u) (Finset.mem_univ q)
          have hrest : (∑ u ∈ Finset.univ.erase q, (3 - dIn K0 Finset.univ u)) = 0 := by
            apply Finset.sum_eq_zero
            intro u hu
            have hne : u ≠ q := (Finset.mem_erase.mp hu).1
            rw [dIn_univ_eq_degree]
            have := hothers u (fun h => hne (Subtype.ext h))
            omega
          rw [hrest, zero_add, dIn_univ_eq_degree, hq1] at hs
          omega
        have hdq : dIn K0 Finset.univ q ≤ 1 := by
          rw [dIn_univ_eq_degree]; omega
        obtain ⟨hPruneNe, hPruneB⟩ :=
          leaf_prune_deficit K0 Finset.univ (Finset.mem_univ q) hbK hdq
        obtain ⟨n, hn, hnB, J, hJ, hJN⟩ :=
          small_deficit_comparison K0 (Finset.univ.erase q) hPruneNe hPruneB hKNo
        have hcErase : (Finset.univ.erase q).card = A0.card - 1 := by
          rw [Finset.card_erase_of_mem (Finset.mem_univ q), Finset.card_univ, hA0card]
        exact hMin n hn (by omega) J hJ hJN
  · have hall : ∀ u : A0, 3 ≤ K0.degree u :=
      fun u => hothers u (fun he => hmem (he ▸ u.property))
    exact no_smaller_on_any_type hMin (by omega) (by omega) K0 hKNo hall

/-! ## Theorem 3: `CW-1` Paid Linear Bound -/

theorem cw1_paid_linear_bound {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (U : Finset V)
    (hU : U.Nonempty)
    (hsize : 2 * U.card - 1 < Fintype.card V)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    (U ∪ paid G Finset.univ U).card ≤ 2 * U.card - 1 + (m2Set G U).card / 2 ∧
    (U ∪ mGe3Set G U).card ≤ 2 * U.card - 1 := by
  have hcw := cw1_weighted_bound G U hU hsize hNo hMin
  have hpaidCard : (paid G Finset.univ U).card = (m2Set G U).card + (mGe3Set G U).card := by
    rw [paid_univ_eq_union, Finset.card_union_of_disjoint (m2Set_disjoint_mGe3Set G U)]
  have hu1 := Finset.card_union_le U (paid G Finset.univ U)
  have hu2 := Finset.card_union_le U (mGe3Set G U)
  have hUpos : 1 ≤ U.card := Finset.card_pos.mpr hU
  exact ⟨by omega, by omega⟩

/-! ## Theorem 4: Linear Minimum Requires Two Weak Contacts -/

theorem linear_minimum_requires_two_weak_contacts {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (U : Finset V)
    (hU : U.Nonempty) (hd : ∀ v, 3 ≤ G.degree v)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V))
    (hsize : 4 * U.card - 3 < Fintype.card V) :
    2 ≤ (weakContacts G Finset.univ U).card := by
  classical
  by_contra hlt
  have hweak : (weakContacts G Finset.univ U).card ≤ 1 := by omega
  have hUpos : 1 ≤ U.card := Finset.card_pos.mpr hU
  have h2size : 2 * U.card - 1 < Fintype.card V := by omega
  have hm2 : (m2Set G U).card ≤ 1 :=
    (Finset.card_le_card (m2Set_subset_weakContacts G U)).trans hweak
  obtain ⟨hXcard, _⟩ := cw1_paid_linear_bound G U hU h2size hNo hMin
  let X := U ∪ paid G Finset.univ U
  have hXle : X.card ≤ 2 * U.card - 1 := by
    change (U ∪ paid G Finset.univ U).card ≤ _
    omega
  have hB := optimized_deficit_union G Finset.univ U (Finset.subset_univ _)
  have hzero : (∑ u ∈ U, (3 - dIn G Finset.univ u)) = 0 := by
    apply Finset.sum_eq_zero
    intro u _
    rw [dIn_univ_eq_degree]
    have := hd u
    omega
  rw [hzero, zero_add] at hB
  have hXne : X.Nonempty := hU.mono Finset.subset_union_left
  obtain ⟨n, hn, hnB, J, hJ, hJN⟩ := small_deficit_comparison G X hXne (hB.trans hweak) hNo
  exact hMin n hn (by omega) J hJ hJN

/-! ## Theorem 5: Linear Minimum Two-Weak Pocket -/

theorem linear_minimum_two_weak_pocket {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (U : Finset V)
    (hU : U.Nonempty) (hd : ∀ v, 3 ≤ G.degree v)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V))
    (hweak : (weakContacts G Finset.univ U).card ≤ 2)
    (hsize : 4 * U.card - 1 < Fintype.card V) :
    let X := U ∪ paid G Finset.univ U
    (weakContacts G Finset.univ U).card = 2 ∧
    (∀ v ∈ X, 2 ≤ dIn G X v) ∧
    bDef G X = 2 ∧
    (X.filter (fun v => dIn G X v = 2)).card = 2 := by
  classical
  let X := U ∪ paid G Finset.univ U
  have hUpos : 1 ≤ U.card := Finset.card_pos.mpr hU
  have h2size : 2 * U.card - 1 < Fintype.card V := by omega
  have hm2 : (m2Set G U).card ≤ 2 :=
    (Finset.card_le_card (m2Set_subset_weakContacts G U)).trans hweak
  obtain ⟨hXcard, _⟩ := cw1_paid_linear_bound G U hU h2size hNo hMin
  have hXle : X.card ≤ 2 * U.card := by
    change (U ∪ paid G Finset.univ U).card ≤ _
    omega
  have hB := optimized_deficit_union G Finset.univ U (Finset.subset_univ _)
  have hzero : (∑ u ∈ U, (3 - dIn G Finset.univ u)) = 0 := by
    apply Finset.sum_eq_zero
    intro u _
    rw [dIn_univ_eq_degree]
    have := hd u
    omega
  rw [hzero, zero_add] at hB
  have hXne : X.Nonempty := hU.mono Finset.subset_union_left
  have hres := minimum_two_deficit_classification G X hXne (hB.trans hweak) hNo hMin (by omega)
  exact ⟨by have := hres.2.1; change bDef G X ≤ _ at hB; omega, hres⟩

/-! ## Theorem 6: Edge-Minimal High-Degree Bounds -/

theorem edge_minimal_high_degree_bounds {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V)
    (hH : (Finset.univ.filter (fun v : V => 4 ≤ G.degree v)).Nonempty)
    (hd : ∀ v, 3 ≤ G.degree v)
    (hind : ∀ u ∈ Finset.univ.filter (fun v : V => 4 ≤ G.degree v),
            ∀ v ∈ Finset.univ.filter (fun v : V => 4 ≤ G.degree v), ¬G.Adj u v)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    let H := Finset.univ.filter (fun v : V => 4 ≤ G.degree v)
    let m1 := ((Finset.univ \ H).filter (fun w => dIn G H w = 1)).card
    let m3 := ((Finset.univ \ H).filter (fun w => dIn G H w = 3)).card
    3 * H.card + 2 ≤ Fintype.card V ∧
    4 + m3 + ∑ h ∈ H, (G.degree h - 4) ≤ m1 ∧
    ∑ v : V, G.degree v ≤ 4 * Fintype.card V - 2 * H.card - 2 := by
  classical
  let H := Finset.univ.filter (fun v : V => 4 ≤ G.degree v)
  let C := Finset.univ \ H
  let m1 := (C.filter (fun w => dIn G H w = 1)).card
  let m2 := (m2Set G H).card
  let m3 := (C.filter (fun w => dIn G H w = 3)).card
  have hCdeg : ∀ w ∈ C, G.degree w = 3 := by
    intro w hw
    have hnot : ¬4 ≤ G.degree w := fun h4 =>
      (Finset.mem_sdiff.mp hw).2 (Finset.mem_filter.mpr ⟨Finset.mem_univ w, h4⟩)
    have h3 := hd w
    omega
  have hdLe3 : ∀ w ∈ C, dIn G H w ≤ 3 := by
    intro w hw
    calc dIn G H w ≤ dIn G Finset.univ w := dIn_le G (Finset.subset_univ H) w
      _ = G.degree w := dIn_univ_eq_degree G w
      _ = 3 := hCdeg w hw
  have hm3eq : mGe3Set G H = C.filter (fun w => dIn G H w = 3) := by
    ext w
    simp only [mGe3Set, C, Finset.mem_filter]
    constructor
    · rintro ⟨hw, hge⟩
      have := hdLe3 w hw
      exact ⟨hw, by omega⟩
    · rintro ⟨hw, he⟩
      exact ⟨hw, by omega⟩
  have hcrossEq : ∑ h ∈ H, G.degree h = ∑ w ∈ C, dIn G H w := by
    have h1 : ∑ h ∈ H, G.degree h = cross G H C := by
      unfold cross
      apply Finset.sum_congr rfl
      intro h hh
      rw [← dIn_univ_eq_degree G h]
      have hp := dIn_partition G (Finset.subset_univ H) h
      have hz : dIn G H h = 0 := by
        unfold dIn
        rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro u hu
        exact hind h hh u hu
      change dIn G H h + dIn G C h = dIn G Finset.univ h at hp
      omega
    rw [h1, cross_comm]
    rfl
  have hsumC : ∑ w ∈ C, dIn G H w = m1 + 2 * m2 + 3 * m3 := by
    have hpt : ∀ w ∈ C, dIn G H w =
        (if dIn G H w = 1 then 1 else 0) +
        2 * (if dIn G H w = 2 then 1 else 0) +
        3 * (if dIn G H w = 3 then 1 else 0) := by
      intro w hw
      have := hdLe3 w hw
      split_ifs <;> omega
    rw [Finset.sum_congr rfl hpt, Finset.sum_add_distrib, Finset.sum_add_distrib,
        ← Finset.mul_sum, ← Finset.mul_sum]
    have hs1 : (∑ w ∈ C, if dIn G H w = 1 then 1 else 0) = m1 := Finset.sum_boole (R := ℕ) _ _
    have hs2 : (∑ w ∈ C, if dIn G H w = 2 then 1 else 0) = m2 := Finset.sum_boole (R := ℕ) _ _
    have hs3 : (∑ w ∈ C, if dIn G H w = 3 then 1 else 0) = m3 := Finset.sum_boole (R := ℕ) _ _
    rw [hs1, hs2, hs3]
  have hCcard : m1 + m2 + m3 ≤ C.card := by
    let F1 := C.filter (fun w => dIn G H w = 1)
    let F2 := C.filter (fun w => dIn G H w = 2)
    let F3 := C.filter (fun w => dIn G H w = 3)
    have hd12 : Disjoint F1 F2 := by
      rw [Finset.disjoint_left]
      intro w h1 h2
      have a := (Finset.mem_filter.mp h1).2
      have b := (Finset.mem_filter.mp h2).2
      omega
    have hd123 : Disjoint (F1 ∪ F2) F3 := by
      rw [Finset.disjoint_left]
      intro w h12 h3
      have c := (Finset.mem_filter.mp h3).2
      rcases Finset.mem_union.mp h12 with h1 | h2
      · have a := (Finset.mem_filter.mp h1).2; omega
      · have b := (Finset.mem_filter.mp h2).2; omega
    have hsub : F1 ∪ F2 ∪ F3 ⊆ C :=
      Finset.union_subset (Finset.union_subset (Finset.filter_subset _ _) (Finset.filter_subset _ _))
        (Finset.filter_subset _ _)
    have hc := Finset.card_le_card hsub
    rw [Finset.card_union_of_disjoint hd123, Finset.card_union_of_disjoint hd12] at hc
    exact hc
  have hsumHC : H.card + C.card = Fintype.card V := by
    have := Finset.card_sdiff_add_card_eq_card (Finset.subset_univ H)
    rw [Finset.card_univ] at this
    change C.card + H.card = Fintype.card V at this
    omega
  have hsumHge : 4 * H.card + ∑ h ∈ H, (G.degree h - 4) = ∑ h ∈ H, G.degree h := by
    calc 4 * H.card + ∑ h ∈ H, (G.degree h - 4)
        = (∑ _h ∈ H, 4) + ∑ h ∈ H, (G.degree h - 4) := by
            simp [Finset.sum_const, Nat.mul_comm]
      _ = ∑ h ∈ H, (4 + (G.degree h - 4)) := (Finset.sum_add_distrib).symm
      _ = ∑ h ∈ H, G.degree h := by
            apply Finset.sum_congr rfl
            intro h hh
            have h4 : 4 ≤ G.degree h := (Finset.mem_filter.mp hh).2
            omega
  have hHpos : 1 ≤ H.card := Finset.card_pos.mpr hH
  have hHlt : H.card < Fintype.card V := by
    obtain ⟨h0, hh0⟩ := hH
    have h4 : 4 ≤ G.degree h0 := (Finset.mem_filter.mp hh0).2
    have hne : (G.neighborFinset h0).Nonempty := Finset.card_pos.mp (by
      rw [SimpleGraph.card_neighborFinset_eq_degree]; omega)
    obtain ⟨w, hw⟩ := hne
    have hwC : w ∈ C := Finset.mem_sdiff.mpr ⟨Finset.mem_univ w,
      fun hwH => hind h0 hh0 w hwH ((G.mem_neighborFinset _ _).mp hw)⟩
    have : 0 < C.card := Finset.card_pos.mpr ⟨w, hwC⟩
    omega
  have hcw0 : m2 + 2 * m3 ≤ 2 * H.card := by
    have := cw0_weighted_bound G H hHlt hNo hMin
    rw [hm3eq] at this
    exact this
  have h3h : 3 * H.card ≤ Fintype.card V := by omega
  have hcw1 : m2 + 2 * m3 ≤ 2 * H.card - 2 := by
    have := cw1_weighted_bound G H hH (by omega) hNo hMin
    rw [hm3eq] at this
    exact this
  have hbound1 : 3 * H.card + 2 ≤ Fintype.card V := by omega
  have hbound2 : 4 + m3 + ∑ h ∈ H, (G.degree h - 4) ≤ m1 := by omega
  have hdegAll : ∑ v : V, G.degree v = (∑ h ∈ H, G.degree h) + ∑ w ∈ C, G.degree w := by
    have hdisHC : Disjoint H C := disjoint_sdiff_self_right
    have hunion : H ∪ C = Finset.univ := Finset.union_sdiff_of_subset (Finset.subset_univ H)
    rw [← hunion, Finset.sum_union hdisHC]
  have hsumCdeg : ∑ w ∈ C, G.degree w = 3 * C.card := by
    calc ∑ w ∈ C, G.degree w = ∑ _w ∈ C, 3 := Finset.sum_congr rfl hCdeg
      _ = 3 * C.card := by simp [Finset.sum_const, Nat.mul_comm]
  have hbound3 : ∑ v : V, G.degree v ≤ 4 * Fintype.card V - 2 * H.card - 2 := by
    rw [hdegAll, hsumCdeg, hcrossEq, hsumC]
    omega
  exact ⟨hbound1, hbound2, hbound3⟩

/-! ## Theorem 7: Minimal `b ≤ 2` Subgraph Has No Cut Vertex -/

theorem minimal_two_defect_no_cut_vertex {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (W : Finset V)
    (_hW : W.Nonempty) (hb : bDef G W ≤ 2)
    (_hsize : 2 * W.card - 1 < Fintype.card V)
    (_hNo : NoDyadic G) (_hMin : NoSmaller (Fintype.card V))
    (hminimal : ∀ S : Finset V, S.Nonempty → S ⊂ W → 2 < bDef G S) :
    ¬∃ v ∈ W, ∃ C1 C2 : Finset V,
      C1.Nonempty ∧ C2.Nonempty ∧ v ∉ C1 ∧ v ∉ C2 ∧
      Disjoint C1 C2 ∧ C1 ∪ C2 = W.erase v ∧
      ∀ a ∈ C1, ∀ b ∈ C2, ¬G.Adj a b := by
  classical
  rintro ⟨v, hv, C1, C2, hC1ne, hC2ne, hv1, hv2, hdis, hunion, hnoedge⟩
  have hbranch : ∀ (A B : Finset V),
      A.Nonempty → B.Nonempty → v ∉ A → v ∉ B →
      Disjoint A B → A ∪ B = W.erase v →
      (∀ a ∈ A, ∀ b ∈ B, ¬G.Adj a b) →
      2 ≤ ∑ u ∈ A, (3 - dIn G W u) := by
    intro A B hAne hBne hvA hvB hdisAB hAB hnoAB
    have hAW : A ⊆ W := fun u hu =>
      Finset.mem_of_mem_erase (hAB ▸ Finset.mem_union_left B hu)
    have hAssub : A ⊂ W := Finset.ssubset_iff_subset_ne.mpr
      ⟨hAW, fun he => hvA (he ▸ hv)⟩
    let S := insert v A
    have hSne : S.Nonempty := ⟨v, Finset.mem_insert_self v A⟩
    have hSW : S ⊆ W := Finset.insert_subset hv hAW
    have hSssub : S ⊂ W := by
      refine Finset.ssubset_iff_subset_ne.mpr ⟨hSW, ?_⟩
      intro he
      obtain ⟨b, hbB⟩ := hBne
      have hbW : b ∈ W := Finset.mem_of_mem_erase (hAB ▸ Finset.mem_union_right A hbB)
      have hbS : b ∈ S := he ▸ hbW
      rcases Finset.mem_insert.mp hbS with rfl | hbA
      · exact hvB hbB
      · exact Finset.disjoint_left.mp hdisAB hbA hbB
    have hminA : 3 ≤ bDef G A := hminimal A hAne hAssub
    have hminS : 3 ≤ bDef G S := hminimal S hSne hSssub
    let dA := ∑ u ∈ A, (3 - dIn G W u)
    let kA := dIn G A v
    have hdInS_eq : ∀ u ∈ A, dIn G S u = dIn G W u := by
      intro u hu
      unfold dIn
      congr 1
      ext w
      simp only [S, Finset.mem_filter, Finset.mem_insert]
      constructor
      · rintro ⟨rfl | hwA, hadj⟩
        · exact ⟨hv, hadj⟩
        · exact ⟨hAW hwA, hadj⟩
      · rintro ⟨hwW, hadj⟩
        by_cases hwv : w = v
        · exact ⟨Or.inl hwv, hadj⟩
        · have hwAB : w ∈ A ∪ B := hAB.symm ▸ Finset.mem_erase.mpr ⟨hwv, hwW⟩
          rcases Finset.mem_union.mp hwAB with hwA | hwB
          · exact ⟨Or.inr hwA, hadj⟩
          · exact absurd hadj (hnoAB u hu w hwB)
    have hbS_eq : bDef G S = (3 - kA) + dA := by
      unfold bDef
      rw [Finset.sum_insert hvA]
      have hvDeg : dIn G S v = kA := by
        unfold dIn kA
        congr 1
        ext w
        simp only [S, Finset.mem_filter, Finset.mem_insert]
        constructor
        · rintro ⟨rfl | hwA, hadj⟩
          · exact absurd hadj (G.loopless.irrefl _)
          · exact ⟨hwA, hadj⟩
        · rintro ⟨hwA, hadj⟩
          exact ⟨Or.inr hwA, hadj⟩
      rw [hvDeg]
      congr 1
      apply Finset.sum_congr rfl
      intro u hu
      rw [hdInS_eq u hu]
    have hbA_le : bDef G A ≤ dA + kA := by
      have hSerase : S.erase v = A := Finset.erase_insert hvA
      have hstep : bDef G A ≤ ∑ u ∈ A, ((3 - dIn G W u) + if G.Adj u v then 1 else 0) := by
        unfold bDef
        apply Finset.sum_le_sum
        intro u hu
        have he := dIn_erase G S (Finset.mem_insert_self v A) u
        rw [hSerase, hdInS_eq u hu] at he
        rw [he]
        split_ifs <;> omega
      rw [Finset.sum_add_distrib] at hstep
      have hcard : (∑ u ∈ A, if G.Adj u v then (1 : Nat) else 0) = kA := by
        rw [Finset.sum_boole (R := ℕ)]
        unfold kA dIn
        have heq : A.filter (fun u => G.Adj u v) = A.filter (fun u => G.Adj v u) := by
          ext u
          simp only [Finset.mem_filter, G.adj_comm u v]
        simp only [Nat.cast_id]
        exact congrArg Finset.card heq
      rw [hcard] at hstep
      exact hstep
    omega
  have hd1 := hbranch C1 C2 hC1ne hC2ne hv1 hv2 hdis hunion hnoedge
  have hd2 := hbranch C2 C1 hC2ne hC1ne hv2 hv1 hdis.symm
    (by rw [Finset.union_comm]; exact hunion) (fun a ha b hb h => hnoedge b hb a ha h.symm)
  have hsub : C1 ∪ C2 ⊆ W := hunion ▸ Finset.erase_subset v W
  have hle : (∑ u ∈ C1, (3 - dIn G W u)) + (∑ u ∈ C2, (3 - dIn G W u)) ≤ bDef G W := by
    rw [← Finset.sum_union hdis]
    exact Finset.sum_le_sum_of_subset hsub
  omega

#print axioms cw0_weighted_bound
#print axioms cw1_weighted_bound
#print axioms cw1_paid_linear_bound
#print axioms linear_minimum_requires_two_weak_contacts
#print axioms linear_minimum_two_weak_pocket
#print axioms edge_minimal_high_degree_bounds
#print axioms minimal_two_defect_no_cut_vertex

end CWDefs
end Clarence
