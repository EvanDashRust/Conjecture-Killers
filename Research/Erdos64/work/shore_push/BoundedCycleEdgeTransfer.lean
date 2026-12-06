import Mathlib.Combinatorics.SimpleGraph.Paths

namespace Erdos64.BoundedCycleEdgeTransfer
open SimpleGraph
variable {V : Type*} {G : SimpleGraph V} {x y a b c : V}

private lemma joinPaths {p : G.Walk x a} {q : G.Walk a y}
    (hp : p.IsPath) (hq : q.IsPath)
    (meet : ∀ z, z ∈ p.support → z ∈ q.support → z = a) :
    (p.append q).IsPath := by
  rw [Walk.isPath_def, Walk.support_append, List.nodup_append]
  refine ⟨hp.support_nodup, hq.support_nodup.tail, ?_⟩
  intro z hz w hw hzw
  subst w
  have : z = a := meet z hz (List.tail_subset _ hw)
  subst z
  have hh := hq.support_nodup
  rw [← q.cons_tail_support, List.nodup_cons] at hh
  exact hh.1 hw

/-- A physical ear whose only old-path contacts are its tips can replace the
intervening old segment, retaining each of its own edges. -/
private lemma replaceMiddle (p : G.Walk x a) (m : G.Walk a b) (s : G.Walk b y)
    (q : G.Walk a b) (hp : (p.append (m.append s)).IsPath) (hq : q.IsPath)
    (hab : a ≠ b) (inter : ∀ z, z ∈ q.support →
      z ∈ (p.append (m.append s)).support → z = a ∨ z = b) :
    (p.append (q.append s)).IsPath := by
  have hms := hp.of_append_right
  have hqS : (q.append s).IsPath := by
    apply joinPaths hq hms.of_append_right
    intro z hqz hsz
    have hz : z ∈ (p.append (m.append s)).support := by
      simp only [Walk.mem_support_append_iff]; exact Or.inr (Or.inr hsz)
    rcases inter z hqz hz with rfl | h
    · exact False.elim (hms.ne_of_mem_support_of_append hab m.start_mem_support hsz rfl)
    · exact h
  apply joinPaths hp.of_append_left hqS
  intro z hpz hqs
  rcases (Walk.mem_support_append_iff _ _).mp hqs with hqz | hsz
  · rcases inter z hqz ((Walk.mem_support_append_iff _ _).mpr (Or.inl hpz)) with h | rfl
    · exact h
    · exact False.elim (hp.ne_of_mem_support_of_append hab.symm hpz
        ((Walk.mem_support_append_iff _ _).mpr (Or.inl m.end_mem_support)) rfl)
  · by_contra h
    exact hp.ne_of_mem_support_of_append h hpz ((Walk.mem_support_append_iff _ _).mpr (Or.inr hsz)) rfl

private lemma orderedSplice [DecidableEq V] (P : G.Walk x y) (hp : P.IsPath) (q : G.Walk a b)
    (hq : q.IsPath) (hab : a ≠ b) (ha : a ∈ P.support)
    (hb : b ∈ (P.dropUntil a ha).support)
    (inter : ∀ z, z ∈ q.support → z ∈ P.support → z = a ∨ z = b) (e : Sym2 V)
    (he : e ∈ q.edges) :
    ∃ t : G.Walk x y, t.IsPath ∧ e ∈ t.edges ∧ t.length + 1 ≤ P.length + q.length := by
  classical
  let p := P.takeUntil a ha
  let m := (P.dropUntil a ha).takeUntil b hb
  let s := (P.dropUntil a ha).dropUntil b hb
  have split : p.append (m.append s) = P := by
    dsimp [p,m,s]; rw [Walk.take_spec, Walk.take_spec]
  have hm : 0 < m.length := by
    exact Nat.pos_of_ne_zero (fun h => Walk.not_nil_of_ne hab (Walk.length_eq_zero_iff.mp h))
  refine ⟨p.append (q.append s), replaceMiddle p m s q (split ▸ hp) hq hab
    (fun z hz hz' => inter z hz (split ▸ hz')), ?_, ?_⟩
  · simp only [Walk.edges_append, List.mem_append]; exact Or.inr (Or.inl he)
  · have hs := congrArg Walk.length split
    simp only [Walk.length_append] at hs ⊢
    omega

private lemma orderedContacts [DecidableEq V] (P : G.Walk x y)
    (ha : a ∈ P.support) (hb : b ∈ P.support) (hab : a ≠ b) :
    b ∈ (P.dropUntil a ha).support ∨ a ∈ (P.dropUntil b hb).support := by
  by_contra! h
  have h₁ : b ∈ (P.takeUntil a ha).support := by
    exact ((Walk.mem_support_append_iff _ _).mp ((P.take_spec ha).symm ▸ hb)).resolve_right h.1
  have h₂ : a ∈ (P.takeUntil b hb).support := by
    exact ((Walk.mem_support_append_iff _ _).mp ((P.take_spec hb).symm ▸ ha)).resolve_right h.2
  exact P.notMem_support_takeUntil_support_takeUntil_subset hab.symm ha h₁ h₂

/-- Two old-path contacts on a simple detour suffice, even if the detour
meets the old path again between its ends. -/
theorem detour_edge (P : G.Walk x y) (hp : P.IsPath) {a b : V} (q : G.Walk a b)
    (hq : q.IsPath) (hab : a ≠ b) (ha : a ∈ P.support) (hb : b ∈ P.support)
    (e : Sym2 V) (he : e ∈ q.edges) :
    ∃ t : G.Walk x y, t.IsPath ∧ e ∈ t.edges ∧ t.length + 1 ≤ P.length + q.length := by
  classical
  by_cases more : ∃ z, z ∈ q.support ∧ z ∈ P.support ∧ z ≠ a ∧ z ≠ b
  · obtain ⟨z,hz,hzp,hza,hzb⟩ := more
    have hsplit : e ∈ (q.takeUntil z hz).edges ∨ e ∈ (q.dropUntil z hz).edges := by
      rw [← List.mem_append, ← Walk.edges_append, Walk.take_spec]; exact he
    rcases hsplit with h | h
    · obtain ⟨t,ht,het,hl⟩ := detour_edge P hp (q.takeUntil z hz) (hq.takeUntil hz)
        hza.symm ha hzp e h
      exact ⟨t,ht,het,hl.trans (Nat.add_le_add_left (q.length_takeUntil_le_length hz) _)⟩
    · obtain ⟨t,ht,het,hl⟩ := detour_edge P hp (q.dropUntil z hz) (hq.dropUntil hz)
        hzb hzp hb e h
      exact ⟨t,ht,het,hl.trans (Nat.add_le_add_left (q.length_dropUntil_le_length hz) _)⟩
  · have only : ∀ z, z ∈ q.support → z ∈ P.support → z = a ∨ z = b := by
      intro z h h'; by_contra! bad; exact more ⟨z,h,h',bad.1,bad.2⟩
    rcases orderedContacts P ha hb hab with h | h
    · exact orderedSplice P hp q hq hab ha h only e he
    · have rev := orderedSplice P hp q.reverse (q.isPath_reverse_iff.mpr hq) hab.symm hb h
        (fun z hz hzp => (only z (by simpa [Walk.support_reverse] using hz) hzp).symm) e
        (by simpa [Walk.edges_reverse] using he)
      simpa using rev
termination_by q.length
decreasing_by
  all_goals
    classical
    first
    | exact Walk.length_takeUntil_lt_length hz hzb
    | exact Walk.length_dropUntil_lt_length hz hza

/-- A simple cycle and a simple terminal path sharing two distinct physical
vertices permit transfer to every cycle edge at a cost of at most length−2. -/
theorem transfer_of_contacts (P : G.Walk x y) (hp : P.IsPath)
    (C : G.Walk c c) (hc : C.IsCycle) (hab : a ≠ b)
    (haP : a ∈ P.support) (hbP : b ∈ P.support)
    (haC : a ∈ C.support) (hbC : b ∈ C.support)
    (e : Sym2 V) (he : e ∈ C.edges) :
    ∃ t : G.Walk x y, t.IsPath ∧ e ∈ t.edges ∧ t.length + 2 ≤ P.length + C.length := by
  classical
  let R := C.rotate a haC
  have hr : R.IsCycle := hc.rotate haC
  have hbR : b ∈ R.support := (C.mem_support_rotate_iff a haC).mpr hbC
  let q := R.takeUntil b hbR
  let s := R.dropUntil b hbR
  have hrsp : q.append s = R := R.take_spec hbR
  have hq : q.IsPath := hr.isPath_takeUntil hbR
  have hs : s.IsPath := (hrsp.symm ▸ hr : (q.append s).IsCycle).isPath_of_append_right
    (Walk.not_nil_of_ne hab)
  have hlen : q.length + s.length = C.length := by
    rw [← Walk.length_append, hrsp]; exact C.length_rotate a haC
  have hqpos : 0 < q.length :=
    Nat.pos_of_ne_zero (fun h => Walk.not_nil_of_ne hab (Walk.length_eq_zero_iff.mp h))
  have hspos : 0 < s.length :=
    Nat.pos_of_ne_zero (fun h => Walk.not_nil_of_ne hab.symm (Walk.length_eq_zero_iff.mp h))
  have heR : e ∈ R.edges := (C.rotate_edges a haC).perm.mem_iff.mpr he
  have hsplit : e ∈ q.edges ∨ e ∈ s.edges := by
    rw [← List.mem_append, ← Walk.edges_append, hrsp]; exact heR
  rcases hsplit with h | h
  · obtain ⟨t,ht,het,hl⟩ := detour_edge P hp q hq hab haP hbP e h
    exact ⟨t,ht,het,by omega⟩
  · obtain ⟨t,ht,het,hl⟩ := detour_edge P hp s hs hab.symm hbP haP e h
    exact ⟨t,ht,het,by omega⟩

/-- Local saturation by a genuine shared physical edge. Edge counts are
natural-number lengths and the conclusion supplies an actual simple path. -/
theorem transfer_of_shared_edge (P : G.Walk x y) (hp : P.IsPath)
    (C : G.Walk c c) (hc : C.IsCycle)
    (sharedP : s(a,b) ∈ P.edges) (sharedC : s(a,b) ∈ C.edges)
    (e : Sym2 V) (he : e ∈ C.edges) :
    ∃ t : G.Walk x y, t.IsPath ∧ e ∈ t.edges ∧ t.length + 2 ≤ P.length + C.length :=
  transfer_of_contacts P hp C hc (P.adj_of_mem_edges sharedP).ne
    (P.fst_mem_support_of_mem_edges sharedP) (P.snd_mem_support_of_mem_edges sharedP)
    (C.fst_mem_support_of_mem_edges sharedC) (C.snd_mem_support_of_mem_edges sharedC) e he

/-- An actual gap in the terminal-path length spectrum makes the union of
short terminal paths closed under bounded cycles sharing an edge. -/
theorem low_paths_saturated (bound r : ℕ)
    (gap : ∀ t : G.Walk x y, t.IsPath → t.length ≤ bound + r - 2 → t.length ≤ bound)
    (C : G.Walk c c) (hc : C.IsCycle) (hr : C.length ≤ r)
    (sharedC : s(a,b) ∈ C.edges)
    (old : ∃ p : G.Walk x y, p.IsPath ∧ p.length ≤ bound ∧ s(a,b) ∈ p.edges)
    (e : Sym2 V) (he : e ∈ C.edges) :
    ∃ q : G.Walk x y, q.IsPath ∧ q.length ≤ bound ∧ e ∈ q.edges := by
  obtain ⟨p,hp,hplen,hpe⟩ := old
  obtain ⟨q,hq,hqe,hqlen⟩ := transfer_of_shared_edge p hp C hc hpe sharedC e he
  exact ⟨q,hq,gap q hq (by omega),hqe⟩

#print axioms detour_edge
#print axioms transfer_of_contacts
#print axioms transfer_of_shared_edge
#print axioms low_paths_saturated
end Erdos64.BoundedCycleEdgeTransfer
