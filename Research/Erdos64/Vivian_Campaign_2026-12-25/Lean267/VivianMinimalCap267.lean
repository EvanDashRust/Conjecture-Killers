import VivianTruncatedPocket262
import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Vivian267
open SimpleGraph Finset
open scoped Classical BigOperators
open Vivian262
set_option maxHeartbeats 4000000
set_option linter.unusedSectionVars false
variable {V : Type*} [DecidableEq V]

/-- Minimality by the actual truncated degree deficit, not by qualification. -/
def StrictSubDef (G : SimpleGraph V) (W : Finset V) : Prop :=
  ∀ X : Finset V,X⊆W→X.Nonempty→X≠W→3≤bDef G X

noncomputable def oldCharge (G : SimpleGraph V) (W A : Finset V) : Nat :=
  ∑v∈A,(3-dIn G W v)

/-- Physical separator partition. The boundary D may include additional sites,
but it misses both physical shores. -/
def ShoreSplit (G : SimpleGraph V) (W A B D : Finset V) : Prop :=
  A⊆W ∧ B⊆W ∧ D⊆W ∧ A.Nonempty ∧ B.Nonempty ∧
    Disjoint A B ∧ Disjoint A D ∧ Disjoint B D ∧ W⊆A∪B∪D ∧
      (∀ a∈A,∀ b∈B,¬G.Adj a b)

lemma dIn_zero_of_no_adj (G : SimpleGraph V) (A : Finset V) (b : V)
    (h : ∀ a∈A,¬G.Adj b a) : dIn G A b=0 := by
  classical
  unfold dIn
  rw [Finset.card_eq_zero]
  apply Finset.eq_empty_iff_forall_notMem.mpr
  intro a ha
  exact h a (mem_filter.mp ha).1 (mem_filter.mp ha).2

lemma dIn_positive_edge (G : SimpleGraph V) (A : Finset V) (b : V)
    (h : 1≤dIn G A b) : ∃a∈A,G.Adj b a := by
  classical
  have hp : (A.filter (fun a=>G.Adj b a)).Nonempty := card_pos.mp h
  obtain ⟨a,ha⟩ := hp
  exact ⟨a,(mem_filter.mp ha).1,(mem_filter.mp ha).2⟩

/-- The optimized physical pocket is still inside the chosen shore plus
its deleted sites, and every weak exterior label is in that boundary. -/
theorem split_paid_weak {G : SimpleGraph V} {W A B D : Finset V}
    (h : ShoreSplit G W A B D) :
    A∪paid G W A⊆A∪D ∧ weakContacts G W A⊆D := by
  classical
  obtain ⟨hAW,hBW,hDW,ha,hb,hAB,hAD,hBD,hcover,hn⟩ := h
  have hp : ∀ v∈W,v∉A→1≤dIn G A v→v∈D := by
    intro v hv hna hd
    rcases mem_union.mp (hcover hv) with hU|hD
    · rcases mem_union.mp hU with hA|hB
      · exact (hna hA).elim
      · obtain ⟨a,hA,hav⟩ := dIn_positive_edge G A v hd
        exact (hn a hA v hB hav.symm).elim
    · exact hD
  constructor
  · intro v hv
    rcases mem_union.mp hv with ha|hp'
    · exact mem_union_left _ ha
    · have hx := mem_filter.mp hp'
      have hxd := mem_sdiff.mp hx.1
      exact mem_union_right _ (hp v hxd.1 hxd.2 (by omega))
  · intro v hv
    have hx := mem_filter.mp hv
    have hxd := mem_sdiff.mp hx.1
    exact hp v hxd.1 hxd.2 hx.2.1

/-- A real separator is impossible if the old charge of one shore plus
the number of deleted sites is at most two. -/
theorem separator_weak_charge {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (h : ShoreSplit G W A B D) :
    3≤oldCharge G W A+(weakContacts G W A).card := by
  classical
  obtain ⟨hpaid,hweak⟩ := split_paid_weak h
  obtain ⟨hAW,hBW,hDW,ha,hb,hAB,hAD,hBD,hcover,hn⟩ := h
  let X := A∪paid G W A
  have hXW : X⊆W := hpaid.trans (union_subset hAW hDW)
  have hXne : X.Nonempty := ha.mono subset_union_left
  have hXproper : X≠W := by
    obtain ⟨v,hv⟩ := hb
    intro he
    have hX : v∈X := he.symm ▸ hBW hv
    rcases mem_union.mp (hpaid hX) with hA|hD
    · exact Finset.disjoint_left.mp hAB hA hv
    · exact Finset.disjoint_left.mp hBD hv hD
  have hmin := hm X hXW hXne hXproper
  have hopt := optimized_deficit_union G W A hAW
  change bDef G X≤oldCharge G W A+(weakContacts G W A).card at hopt
  omega


theorem separator_charge {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (h : ShoreSplit G W A B D) :
    3≤oldCharge G W A+D.card := by
  classical
  obtain ⟨hpaid,hweak⟩ := split_paid_weak h
  obtain ⟨hAW,hBW,hDW,ha,hb,hAB,hAD,hBD,hcover,hn⟩ := h
  let X := A∪paid G W A
  have hXW : X⊆W := hpaid.trans (union_subset hAW hDW)
  have hXne : X.Nonempty := ha.mono subset_union_left
  have hXproper : X≠W := by
    obtain ⟨v,hv⟩ := hb
    intro he
    have hX : v∈X := he.symm ▸ hBW hv
    rcases mem_union.mp (hpaid hX) with hA|hD
    · exact Finset.disjoint_left.mp hAB hA hv
    · exact Finset.disjoint_left.mp hBD hv hD
  have hmin := hm X hXW hXne hXproper
  have hopt := optimized_deficit_union G W A hAW
  change bDef G X≤oldCharge G W A+(weakContacts G W A).card at hopt
  have hc := card_le_card hweak
  omega

lemma split_symm {G : SimpleGraph V} {W A B D : Finset V}
    (h : ShoreSplit G W A B D) : ShoreSplit G W B A D := by
  obtain ⟨hAW,hBW,hDW,ha,hb,hAB,hAD,hBD,hcover,hn⟩ := h
  refine ⟨hBW,hAW,hDW,hb,ha,hAB.symm,hBD,hAD,?_,?_⟩
  · simpa only [union_comm A B] using hcover
  · intro b hb a ha h'
    exact hn a ha b hb h'.symm

lemma split_charge_sum {G : SimpleGraph V} {W A B D : Finset V}
    (h : ShoreSplit G W A B D) :
    oldCharge G W A+oldCharge G W B≤bDef G W := by
  obtain ⟨hAW,hBW,_,_,_,hAB,_,_,_,_⟩ := h
  unfold oldCharge bDef
  rw [←sum_union hAB]
  exact Finset.sum_le_sum_of_subset (union_subset hAW hBW)

/-- Every genuinely minimal deficit-two or deficit-three physical region
has no separator consisting of zero or one site. No degree-bound input. -/
theorem minDef_no_one_cut {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W≤3)
    (h : ShoreSplit G W A B D) (hd : D.card≤1) : False := by
  have hA := separator_charge hm h
  have hB := separator_charge hm (split_symm h)
  have hs := split_charge_sum h
  omega

/-- A separator with at most two deleted sites must have a deficiency
on *each* of its shores. In particular one cannot separate a terminal-
free component from the remaining ports. -/
theorem no_port_free_shore {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (h : ShoreSplit G W A B D) (hd : D.card≤2)
    (hA : ∀ v∈A,3≤dIn G W v) : False := by
  have hz : oldCharge G W A=0 := by
    unfold oldCharge
    apply sum_eq_zero
    intro v hv
    have := hA v hv
    omega
  have hmin := separator_charge hm h
  omega

/-- Every two-cut of a strict minimal physical region contains a
positive old charge on each side. -/
theorem two_cut_charges {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (h : ShoreSplit G W A B D) (hd : D.card≤2) :
    1≤oldCharge G W A ∧ 1≤oldCharge G W B := by
  have hA := separator_charge hm h
  have hB := separator_charge hm (split_symm h)
  omega

/-- Adding a virtual clique on all defective sites prevents any physical
split with at most two boundary sites. Specialized to two ports, this
is the two-bivalent completion; no claim the virtual edge is dyadic-free. -/
def portClique (G : SimpleGraph V) (P : Finset V) : SimpleGraph V where
  Adj a b := G.Adj a b ∨ (a≠b∧a∈P∧b∈P)
  symm := ⟨by
    intro a b h
    rcases h with h|⟨hne,ha,hb⟩
    · exact Or.inl h.symm
    · exact Or.inr ⟨hne.symm,hb,ha⟩⟩
  loopless := ⟨by
    intro a h
    rcases h with h|h
    · exact h.ne rfl
    · exact h.1 rfl⟩

theorem portClique_no_two_cut {G : SimpleGraph V} {W P A B D : Finset V}
    (hm : StrictSubDef G W) (hgood : ∀ v∈W,v∉P→3≤dIn G W v)
    (h : ShoreSplit (portClique G P) W A B D) (hd : D.card≤2) : False := by
  obtain ⟨hAW,hBW,hDW,hA,hB,hAB,hAD,hBD,hcover,hn⟩ := h
  have hphys : ShoreSplit G W A B D :=
    ⟨hAW,hBW,hDW,hA,hB,hAB,hAD,hBD,hcover,
      fun a ha b hb hab=>hn a ha b hb (Or.inl hab)⟩
  by_cases hpa : ∃ a∈A,a∈P
  · obtain ⟨a,ha,hpa⟩ := hpa
    apply no_port_free_shore hm (split_symm hphys) hd
    intro b hb
    apply hgood b (hBW hb)
    intro hpb
    have hne : a≠b := fun he=>Finset.disjoint_left.mp hAB (he ▸ ha) hb
    exact hn a ha b hb (Or.inr ⟨hne,hpa,hpb⟩)
  · apply no_port_free_shore hm hphys hd
    intro a ha
    exact hgood a (hAW ha) (fun hp=>hpa ⟨a,ha,hp⟩)


/-- Delete vertex incidences on the ambient carrier. Isolated deleted
vertices are never used as path endpoints. -/
def deleteSites (G : SimpleGraph V) (D : Finset V) : SimpleGraph V where
  Adj a b := G.Adj a b∧a∉D∧b∉D
  symm := ⟨fun _ _ h=>⟨h.1.symm,h.2.2,h.2.1⟩⟩
  loopless := ⟨fun _ h=>h.1.ne rfl⟩

/-- A failure of physical connectivity after deleting a set supplies a
genuine separator partition of the original graph. -/
theorem reach_failure_split [Fintype V] {G : SimpleGraph V} {D : Finset V} {a b : V}
    (ha : a∉D) (hb : b∉D) (hn : ¬(deleteSites G D).Reachable a b) :
    ∃ A B : Finset V,ShoreSplit G univ A B D := by
  classical
  let A : Finset V := univ.filter (fun v=>v∉D∧(deleteSites G D).Reachable a v)
  let B : Finset V := univ\(A∪D)
  have hAm : ∀ v : V,v∈A↔v∉D∧(deleteSites G D).Reachable a v := by simp [A]
  have hBm : ∀ v : V,v∈B↔v∉A∧v∉D := by simp [B]
  have haA : a∈A := (hAm a).mpr ⟨ha,SimpleGraph.Reachable.refl a⟩
  have hbB : b∈B := (hBm b).mpr ⟨fun h=>hn ((hAm b).mp h).2,hb⟩
  refine ⟨A,B,subset_univ _,subset_univ _,subset_univ _,⟨a,haA⟩,⟨b,hbB⟩,?_,?_,?_,?_,?_⟩
  · rw [Finset.disjoint_left]
    intro v hv hw
    exact ((hBm v).mp hw).1 hv
  · rw [Finset.disjoint_left]
    intro v hv hw
    exact ((hAm v).mp hv).1 hw
  · rw [Finset.disjoint_left]
    intro v hv hw
    exact ((hBm v).mp hv).2 hw
  · intro v hv
    by_cases hD : v∈D
    · exact mem_union_right _ hD
    by_cases hA : v∈A
    · exact mem_union_left _ (mem_union_left _ hA)
    · exact mem_union_left _ (mem_union_right _ ((hBm v).mpr ⟨hA,hD⟩))
  · intro v hv w hw he
    have hv' := (hAm v).mp hv
    have hw' := (hBm w).mp hw
    have e : (deleteSites G D).Adj v w := ⟨he,hv'.1,hw'.2⟩
    exact hw'.1 ((hAm w).mpr ⟨hw'.2,hv'.2.trans e.reachable⟩)

/-- Actual one-site deletion connectivity, not just an abstract cut
test, from strict truncated-deficit minimality. -/
theorem minDef_oneDeletionRoutes [Fintype V] {G : SimpleGraph V}
    (hm : StrictSubDef G (univ : Finset V)) (hdef : bDef G univ≤3)
    (D : Finset V) (hd : D.card≤1) (a b : V) (ha : a∉D) (hb : b∉D) :
    (deleteSites G D).Reachable a b := by
  by_contra hn
  obtain ⟨A,B,h⟩ := reach_failure_split ha hb hn
  exact minDef_no_one_cut hm hdef h hd

/-- Actual two-site deletion connectivity for the virtual port clique. -/
theorem portClique_twoDeletionRoutes [Fintype V] {G : SimpleGraph V}
    (hm : StrictSubDef G (univ : Finset V)) (P : Finset V)
    (hgood : ∀ v,v∉P→3≤dIn G univ v)
    (D : Finset V) (hd : D.card≤2) (a b : V) (ha : a∉D) (hb : b∉D) :
    (deleteSites (portClique G P) D).Reachable a b := by
  by_contra hn
  obtain ⟨A,B,h⟩ := reach_failure_split ha hb hn
  exact portClique_no_two_cut hm (fun v _=>hgood v) h hd

/-- Add one actual fresh apex, not a clique of three virtual edges. -/
def portApex (G : SimpleGraph V) (P : Finset V) : SimpleGraph (Option V) where
  Adj a b := match a,b with
    | some x,some y => G.Adj x y
    | none,some y => y∈P
    | some x,none => x∈P
    | none,none => False
  symm := ⟨by intro a b h; cases a <;> cases b <;> first | exact h | exact h.symm⟩
  loopless := ⟨by intro a h; cases a with | none => exact h | some v => exact h.ne rfl⟩

/-- Restrict a completed carrier to its old vertices. -/
def oldSites [Fintype V] (S : Finset (Option V)) : Finset V :=
  univ.filter (fun v=>some v∈S)

lemma oldSites_mem [Fintype V] {S : Finset (Option V)} {v : V} :
    v∈oldSites S ↔ some v∈S := by simp [oldSites]

lemma oldSites_card_le [Fintype V] (S : Finset (Option V)) :
    (oldSites S).card≤S.card := by
  have hsub : (oldSites S).image some⊆S := by
    intro x hx
    obtain ⟨v,hv,rfl⟩ := mem_image.mp hx
    exact oldSites_mem.mp hv
  rw [←card_image_of_injective (oldSites S) (Option.some_injective V)]
  exact card_le_card hsub

lemma oldSites_card_with_apex [Fintype V] (S : Finset (Option V)) (h : none∈S) :
    (oldSites S).card+1≤S.card := by
  have hsub : insert none ((oldSites S).image some)⊆S := by
    intro x hx
    rcases mem_insert.mp hx with rfl|hx
    · exact h
    · obtain ⟨v,hv,rfl⟩ := mem_image.mp hx
      exact oldSites_mem.mp hv
  have hn : none∉(oldSites S).image some := by simp
  have hc := card_le_card hsub
  rwa [card_insert_of_notMem hn,card_image_of_injective _ (Option.some_injective V)] at hc

lemma oldSites_nonempty [Fintype V] {S : Finset (Option V)} (hs : S.Nonempty) (hn : none∉S) :
    (oldSites S).Nonempty := by
  obtain ⟨s,hs⟩ := hs
  cases s with
  | none => exact (hn hs).elim
  | some s => exact ⟨s,oldSites_mem.mpr hs⟩

/-- The old parts of the apex separator form an actual original graph
separator as soon as both shores have an old vertex. -/
lemma apex_old_split [Fintype V] {G : SimpleGraph V} {P : Finset V} {A B D : Finset (Option V)}
    (h : ShoreSplit (portApex G P) univ A B D)
    (ha : (oldSites A).Nonempty) (hb : (oldSites B).Nonempty) :
    ShoreSplit G univ (oldSites A) (oldSites B) (oldSites D) := by
  obtain ⟨_,_,_,_,_,hAB,hAD,hBD,hcover,hn⟩ := h
  refine ⟨subset_univ _,subset_univ _,subset_univ _,ha,hb,?_,?_,?_,?_,?_⟩
  · rw [Finset.disjoint_left]
    intro v ha hb
    exact Finset.disjoint_left.mp hAB (oldSites_mem.mp ha) (oldSites_mem.mp hb)
  · rw [Finset.disjoint_left]
    intro v ha hd
    exact Finset.disjoint_left.mp hAD (oldSites_mem.mp ha) (oldSites_mem.mp hd)
  · rw [Finset.disjoint_left]
    intro v hb hd
    exact Finset.disjoint_left.mp hBD (oldSites_mem.mp hb) (oldSites_mem.mp hd)
  · intro v hv
    have h := hcover (mem_univ (some v))
    rcases mem_union.mp h with h|h
    · rcases mem_union.mp h with h|h
      · exact mem_union_left _ (mem_union_left _ (oldSites_mem.mpr h))
      · exact mem_union_left _ (mem_union_right _ (oldSites_mem.mpr h))
    · exact mem_union_right _ (oldSites_mem.mpr h)
  · intro a ha b hb e
    exact hn (some a) (oldSites_mem.mp ha) (some b) (oldSites_mem.mp hb) e

/-- Fresh-apex completion has no separator of order <=2 when the original
strict region has truncated deficit <=3 and the apex has >=3 ports. -/
theorem apex_no_two_cut [Fintype V] {G : SimpleGraph V}
    (hm : StrictSubDef G (univ : Finset V)) (hdef : bDef G univ≤3)
    (P : Finset V) (hP : 3≤P.card)
    (hgood : ∀ v,v∉P→3≤dIn G univ v)
    {A B D : Finset (Option V)} (h : ShoreSplit (portApex G P) univ A B D)
    (hd : D.card≤2) : False := by
  classical
  have hcopy := h
  obtain ⟨_,_,_,hA,hB,hAB,hAD,hBD,hcover,hn⟩ := h
  by_cases hD : none∈D
  · have hA' := oldSites_nonempty hA (fun he=>Finset.disjoint_left.mp hAD he hD)
    have hB' := oldSites_nonempty hB (fun he=>Finset.disjoint_left.mp hBD he hD)
    have hc := oldSites_card_with_apex D hD
    exact minDef_no_one_cut hm hdef (apex_old_split hcopy hA' hB') (by omega)
  · have hex : ∃v∈P,some v∉D := by
      by_contra! hh
      have hsub : P⊆oldSites D := fun v hv=>oldSites_mem.mpr (hh v hv)
      have hc := card_le_card hsub
      have hd' := oldSites_card_le D
      omega
    obtain ⟨v,hv,hvD⟩ := hex
    have ha_or_b : none∈A∨none∈B := by
      have hc := hcover (mem_univ none)
      rcases mem_union.mp hc with hc|hc
      · exact mem_union.mp hc
      · exact (hD hc).elim
    have hdo := oldSites_card_le D
    rcases ha_or_b with hna|hnb
    · have hvA : some v∈A := by
        have hc := hcover (mem_univ (some v))
        rcases mem_union.mp hc with hc|hc
        · rcases mem_union.mp hc with ha|hb
          · exact ha
          · exact (hn none hna (some v) hb hv).elim
        · exact (hvD hc).elim
      have hA' : (oldSites A).Nonempty := ⟨v,oldSites_mem.mpr hvA⟩
      have hB' := oldSites_nonempty hB (fun he=>Finset.disjoint_left.mp hAB hna he)
      apply no_port_free_shore hm (split_symm (apex_old_split hcopy hA' hB')) (by omega)
      intro w hw
      apply hgood
      intro hp
      exact hn none hna (some w) (oldSites_mem.mp hw) hp
    · have hvB : some v∈B := by
        have hc := hcover (mem_univ (some v))
        rcases mem_union.mp hc with hc|hc
        · rcases mem_union.mp hc with ha|hb
          · exact (hn (some v) ha none hnb hv).elim
          · exact hb
        · exact (hvD hc).elim
      have hB' : (oldSites B).Nonempty := ⟨v,oldSites_mem.mpr hvB⟩
      have hA' := oldSites_nonempty hA (fun he=>Finset.disjoint_left.mp hAB he hnb)
      apply no_port_free_shore hm (apex_old_split hcopy hA' hB') (by omega)
      intro w hw
      apply hgood
      intro hp
      exact hn (some w) (oldSites_mem.mp hw) none hnb hp

theorem apex_twoDeletionRoutes [Fintype V] {G : SimpleGraph V}
    (hm : StrictSubDef G (univ : Finset V)) (hdef : bDef G univ≤3)
    (P : Finset V) (hP : 3≤P.card) (hgood : ∀ v,v∉P→3≤dIn G univ v)
    (D : Finset (Option V)) (hd : D.card≤2) (a b : Option V) (ha : a∉D) (hb : b∉D) :
    (deleteSites (portApex G P) D).Reachable a b := by
  by_contra hn
  obtain ⟨A,B,h⟩ := reach_failure_split ha hb hn
  exact apex_no_two_cut hm hdef P hP hgood h hd


/-- Exact charge decomposition of the actual partition. -/
lemma split_charge_exact {G : SimpleGraph V} {W A B D : Finset V}
    (h : ShoreSplit G W A B D) :
    oldCharge G W A+oldCharge G W B+oldCharge G W D=bDef G W := by
  obtain ⟨hAW,hBW,hDW,_,_,hAB,hAD,hBD,hcov,_⟩ := h
  have he : A∪B∪D=W := Subset.antisymm (union_subset (union_subset hAW hBW) hDW) hcov
  have hd : Disjoint (A∪B) D := disjoint_union_left.mpr ⟨hAD,hBD⟩
  unfold oldCharge bDef
  rw [←sum_union hAB,←sum_union hd,he]

/-- At a strict minimal deficit-two region every genuine separating pair
has one deficient site on each shore, none among the deleted pair, and
every deleted site has one or two contacts into EACH shore. -/
theorem exact_two_cut_contacts {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2)
    (h : ShoreSplit G W A B D) (hd : D.card≤2) :
    D.card=2 ∧ oldCharge G W A=1 ∧ oldCharge G W B=1 ∧ oldCharge G W D=0 ∧
      weakContacts G W A=D ∧ weakContacts G W B=D := by
  have hA := separator_weak_charge hm h
  have hB := separator_weak_charge hm (split_symm h)
  have hsa := (split_paid_weak h).2
  have hsb := (split_paid_weak (split_symm h)).2
  have hca := card_le_card hsa
  have hcb := card_le_card hsb
  have hs := split_charge_exact h
  have he : (weakContacts G W A).card=D.card ∧ (weakContacts G W B).card=D.card := by omega
  refine ⟨by omega,by omega,by omega,by omega,?_,?_⟩
  · exact eq_of_subset_of_card_le hsa (by omega)
  · exact eq_of_subset_of_card_le hsb (by omega)

/-- Degree splits over disjoint site sets. -/
lemma dIn_union_disjoint (G : SimpleGraph V) {A B : Finset V}
    (h : Disjoint A B) (v : V) : dIn G (A∪B) v=dIn G A v+dIn G B v := by
  classical
  have he : (A∪B)\A=B := by
    ext a
    simp only [mem_sdiff,mem_union]
    constructor
    · rintro ⟨ha|hb,hn⟩
      · exact (hn ha).elim
      · exact hb
    · intro hb
      exact ⟨Or.inr hb,fun ha=>Finset.disjoint_left.mp h ha hb⟩
  have h' := dIn_partition G (subset_union_left : A⊆A∪B) v
  rw [he] at h'
  exact h'.symm

/-- A separator vertex of a strict deficit-two region has degree three,
four or five. This is an unconditional structural ceiling on separator
sites, even when the host degree is unbounded. -/
theorem strict_two_cut_degree_bound {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2)
    (h : ShoreSplit G W A B D) (hd : D.card≤2)
    (v : V) (hv : v∈D) :
    3≤dIn G W v ∧ dIn G W v≤5 ∧
      1≤dIn G A v ∧ dIn G A v≤2 ∧ 1≤dIn G B v ∧ dIn G B v≤2 := by
  classical
  obtain ⟨hc,hA,hB,hD,hwa,hwb⟩ := exact_two_cut_contacts hm hdef h hd
  have hgood : 3≤dIn G W v := by
    unfold oldCharge at hD
    have hle : 3-dIn G W v≤∑ w∈D,(3-dIn G W w) :=
      single_le_sum (f:=fun w=>3-dIn G W w) (fun _ _=>Nat.zero_le _) hv
    omega
  have ha' : v∈weakContacts G W A := hwa.symm ▸ hv
  have hb' : v∈weakContacts G W B := hwb.symm ▸ hv
  have ha := (mem_filter.mp ha').2
  have hb := (mem_filter.mp hb').2
  obtain ⟨hAW,hBW,hDW,_,_,hAB,hAD,hBD,hcover,_⟩ := h
  have he : A∪B∪D=W := Subset.antisymm (union_subset (union_subset hAW hBW) hDW) hcover
  have hdis : Disjoint (A∪B) D := disjoint_union_left.mpr ⟨hAD,hBD⟩
  have hdv : dIn G D v≤1 := by
    unfold dIn
    have hs : D.filter (fun w=>G.Adj v w)⊆D.erase v := by
      intro w hw
      have h := mem_filter.mp hw
      exact mem_erase.mpr ⟨h.2.ne.symm,h.1⟩
    have hle := card_le_card hs
    rw [card_erase_of_mem hv,hc] at hle
    exact hle
  have he' : dIn G W v=dIn G A v+dIn G B v+dIn G D v := by
    rw [←he,dIn_union_disjoint G hdis,dIn_union_disjoint G hAB]
  exact ⟨hgood,by omega,ha.1,ha.2,hb.1,hb.2⟩


/-- General deletion loss, charged separately from the old deficit. -/
theorem deletion_charge (G : SimpleGraph V) {W X : Finset V} (hX : X⊆W) :
    bDef G X ≤ oldCharge G W X + cross G (W\X) X := by
  classical
  unfold bDef oldCharge
  rw [cross_comm G]
  unfold cross
  rw [←sum_add_distrib]
  apply sum_le_sum
  intro v hv
  have h := dIn_partition G hX v
  omega

lemma dIn_self_remove (G : SimpleGraph V) (W : Finset V) (v : V) :
    dIn G (W.erase v) v=dIn G W v := by
  classical
  unfold dIn
  congr 1
  ext x
  simp only [mem_filter,mem_erase]
  constructor
  · rintro ⟨⟨_,hx⟩,he⟩
    exact ⟨hx,he⟩
  · rintro ⟨hx,he⟩
    exact ⟨⟨he.ne.symm,hx⟩,he⟩

lemma erase_charge_old (G : SimpleGraph V) (W : Finset V) {v : V} (hv : v∈W) :
    oldCharge G W (W.erase v)+(3-dIn G W v)=bDef G W := by
  unfold oldCharge bDef
  exact sum_erase_add _ _ hv

lemma erase_nonempty_of_neighbor (G : SimpleGraph V) (W : Finset V) {v : V}
    (h : 1≤dIn G W v) : (W.erase v).Nonempty := by
  obtain ⟨w,hw,he⟩ := dIn_positive_edge G W v h
  exact ⟨w,mem_erase.mpr ⟨he.ne.symm,hw⟩⟩

/-- No leaf or isolate in a strict minimal region of deficit two. -/
theorem strict_two_minDegree {G : SimpleGraph V} {W : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2) :
    ∀ v∈W,2≤dIn G W v := by
  intro v hv
  have hvold := erase_charge_old G W hv
  by_contra! hlo
  have h1 : dIn G W v=1 := by omega
  let X := W.erase v
  have hX : X⊆W := erase_subset _ _
  have hne : X.Nonempty := erase_nonempty_of_neighbor G W (by omega)
  have hp : X≠W := by
    intro he
    have hmem : v∈X := by rw [he];exact hv
    exact notMem_erase v W hmem
  have hmin := hm X hX hne hp
  have hdc := deletion_charge G hX
  have he : W\X={v} := by
    ext w
    simp only [mem_sdiff,X,mem_erase,mem_singleton]
    constructor
    · rintro ⟨hw,hn⟩
      by_contra! he
      exact hn ⟨he,hw⟩
    · rintro rfl
      exact ⟨hv,by simp⟩
  rw [he] at hdc
  have hcross : cross G {v} X=dIn G W v := by
    unfold cross
    simp [X,dIn_self_remove]
  rw [hcross] at hdc
  rw [hdef] at hvold
  change oldCharge G W X+(3-dIn G W v)=2 at hvold
  omega

/-- Actual two bivalents, not two units concentrated at a leaf. -/
theorem strict_two_ports {G : SimpleGraph V} {W : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2) :
    (W.filter (fun v=>dIn G W v=2)).card=2 := by
  classical
  have hc : (∑ v∈W,if dIn G W v=2 then (1:Nat) else 0)=(W.filter (fun v=>dIn G W v=2)).card := Finset.sum_boole (R:=ℕ) _ _
  rw [←hc]
  calc
    _ = bDef G W := by
      unfold bDef
      apply sum_congr rfl
      intro v hv
      have h := strict_two_minDegree hm hdef v hv
      split_ifs <;> omega
    _ = 2 := hdef


lemma dIn_adjacent_erase (G : SimpleGraph V) (W : Finset V) {u v : V}
    (hv : v∈W) (he : G.Adj u v) :
    dIn G (W.erase v) u+1=dIn G W u := by
  classical
  unfold dIn
  have hx : (W.erase v).filter (fun w=>G.Adj u w)=(W.filter (fun w=>G.Adj u w)).erase v := by
    ext w
    simp only [mem_filter,mem_erase]
    tauto
  rw [hx,card_erase_of_mem (mem_filter.mpr ⟨hv,he⟩)]
  have hpos : 1≤(W.filter (fun w=>G.Adj u w)).card :=
    card_pos.mpr ⟨v,mem_filter.mpr ⟨hv,he⟩⟩
  exact Nat.sub_add_cancel hpos

/-- The two bivalents of a strict minimal deficit-two region cannot
be adjacent: deleting both repairs the two deficits for at most two
lost exterior incidences. -/
theorem strict_two_ports_nonadjacent {G : SimpleGraph V} {W : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2) {u v : V}
    (hu : u∈W) (hv : v∈W) (hu2 : dIn G W u=2) (hv2 : dIn G W v=2) :
    ¬G.Adj u v := by
  classical
  intro he
  have hne : u≠v := he.ne
  let X := (W.erase u).erase v
  have hX : X⊆W := (erase_subset v _).trans (erase_subset u W)
  have huv : v∈W.erase u := mem_erase.mpr ⟨hne.symm,hv⟩
  have huEq : dIn G X u=1 := by
    have h := dIn_adjacent_erase G (W.erase u) huv he
    rw [dIn_self_remove,hu2] at h
    change dIn G X u+1=2 at h
    omega
  have hvEq : dIn G X v=1 := by
    have h := dIn_adjacent_erase G W hu he.symm
    rw [hv2] at h
    change dIn G (W.erase u) v+1=2 at h
    change dIn G ((W.erase u).erase v) v=1
    rw [dIn_self_remove]
    omega
  have heX : W\X={u,v} := by
    ext w
    simp only [X,mem_sdiff,mem_erase,mem_insert,mem_singleton]
    constructor
    · rintro ⟨hw,hn⟩
      by_contra! h
      exact hn ⟨h.2,h.1,hw⟩
    · rintro (rfl|rfl)
      · exact ⟨hu,by simp⟩
      · exact ⟨hv,by simp⟩
  have hold : oldCharge G W X=0 := by
    have h1 := erase_charge_old G W hu
    have h2 : oldCharge G W X+(3-dIn G W v)=oldCharge G W (W.erase u) := by
      unfold oldCharge
      exact sum_erase_add _ _ huv
    omega
  have hpos : X.Nonempty := by
    obtain ⟨w,hw,_⟩ := dIn_positive_edge G X u (by omega)
    exact ⟨w,hw⟩
  have hproper : X≠W := by
    intro h
    have hXv : u∈X := h.symm ▸ hu
    exact (mem_erase.mp (mem_erase.mp hXv).2).1 rfl
  have hmin := hm X hX hpos hproper
  have hdel := deletion_charge G hX
  rw [heX] at hdel
  have hc : cross G {u,v} X=2 := by
    unfold cross
    rw [sum_insert (by simpa using hne),sum_singleton,huEq,hvEq]
  rw [hold,hc] at hdel
  omega


/-- Exact effective-charge identity, valid even when original degrees
are below three. It records absorption among the paid vertices, which
the raw weak-contact count discards. -/
theorem effective_paid_identity (G : SimpleGraph V) {W U : Finset V} (hUW : U⊆W) :
    let P := paid G W U
    let X := U∪P
    bDef G X =
      (∑u∈U,(3+dIn G (W\X) u-dIn G W u))+
      (P.filter (fun v=>dIn G U v=2∧dIn G P v=0)).card := by
  classical
  let P := paid G W U
  let X := U∪P
  have hP : P⊆W\U := filter_subset _ _
  have hdis : Disjoint U P := by
    rw [Finset.disjoint_left]
    intro v hv hp
    exact (mem_sdiff.mp (hP hp)).2 hv
  have hXW : X⊆W := union_subset hUW (fun v hv=>(mem_sdiff.mp (hP hv)).1)
  change bDef G X=(∑u∈U,(3+dIn G (W\X) u-dIn G W u))+
      (P.filter (fun v=>dIn G U v=2∧dIn G P v=0)).card
  unfold bDef
  change (∑v∈U∪P,(3-dIn G X v))=_
  rw [sum_union hdis]
  congr 1
  · apply sum_congr rfl
    intro v hv
    have h := dIn_partition G hXW v
    omega
  · have hc : (∑ v∈P,if dIn G U v=2∧dIn G P v=0 then (1:Nat) else 0)=(P.filter (fun v=>dIn G U v=2∧dIn G P v=0)).card := Finset.sum_boole (R:=ℕ) _ _
    rw [←hc]
    apply sum_congr rfl
    intro v hv
    have hp : 2≤dIn G U v := (mem_filter.mp hv).2
    have he : dIn G X v=dIn G U v+dIn G P v := dIn_union_disjoint G hdis v
    split_ifs <;> omega


/-- Removing a bivalent increases total truncated deficit by at most one.
This is the actual finite comparison behind the new qualifying-size ceiling. -/
theorem bivalent_delete_bound (G : SimpleGraph V) {W : Finset V} {v : V}
    (hv : v∈W) (hv2 : dIn G W v=2) :
    bDef G (W.erase v)≤bDef G W+1 := by
  classical
  let X := W.erase v
  have hX : X⊆W := erase_subset _ _
  have hdel := deletion_charge G hX
  have he : W\X={v} := by
    ext w
    simp only [mem_sdiff,X,mem_erase,mem_singleton]
    constructor
    · rintro ⟨hw,hn⟩
      by_contra! he
      exact hn ⟨he,hw⟩
    · rintro rfl
      exact ⟨hv,by simp⟩
  rw [he] at hdel
  have hcross : cross G {v} X=2 := by
    unfold cross
    simp [X,dIn_self_remove,hv2]
  rw [hcross] at hdel
  have hold := erase_charge_old G W hv
  change oldCharge G W X+(3-dIn G W v)=bDef G W at hold
  change bDef G X≤bDef G W+1
  omega

/-- Exact star restriction: every neighbor of either bivalent has full
degree three in the strict two-defect region. A high neighbor would
absorb the lost edge at zero deficit and contradict the subset test. -/
theorem bivalent_neighbor_degree_three {G : SimpleGraph V} {W : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2) {v u : V}
    (hv : v∈W) (hu : u∈W) (hv2 : dIn G W v=2) (he : G.Adj v u) :
    dIn G W u=3 := by
  classical
  have huMin := strict_two_minDegree hm hdef u hu
  have huNot2 : dIn G W u≠2 := fun hu2=>strict_two_ports_nonadjacent hm hdef hv hu hv2 hu2 he
  by_contra! hnot
  have hu4 : 4≤dIn G W u := by omega
  let X := W.erase v
  have hX : X⊆W := erase_subset _ _
  have huX : u∈X := mem_erase.mpr ⟨he.ne.symm,hu⟩
  have hproper : X≠W := by
    intro he'
    have hvX : v∈X := by rw [he'];exact hv
    exact notMem_erase v W hvX
  have hmin := hm X hX ⟨u,huX⟩ hproper
  have heX : W\X={v} := by
    ext w
    simp only [mem_sdiff,X,mem_erase,mem_singleton]
    constructor
    · rintro ⟨hw,hn⟩
      by_contra! he'
      exact hn ⟨he',hw⟩
    · rintro rfl
      exact ⟨hv,by simp⟩
  have hpoint : ∀ w∈X,3-dIn G X w+(if w=u then 1 else 0)≤
       (3-dIn G W w)+dIn G {v} w := by
    intro w hw
    have hd := dIn_partition G hX w
    rw [heX] at hd
    by_cases hw' : w=u
    · subst w
      have hdx : dIn G {v} u=1 := by
        unfold dIn
        rw [Finset.filter_singleton,if_pos he.symm,card_singleton]
      rw [hdx] at hd ⊢
      simp only [ite_true]
      omega
    · simp only [hw',ite_false,add_zero]
      omega
  have hsum := sum_le_sum hpoint
  rw [sum_add_distrib,sum_add_distrib] at hsum
  have hite : (∑w∈X,if w=u then (1:Nat) else 0)=1 := by simp [huX]
  rw [hite] at hsum
  change bDef G X+1≤oldCharge G W X+cross G X {v} at hsum
  rw [cross_comm G X {v}] at hsum
  have hcross : cross G {v} X=2 := by
    unfold cross
    simp [X,dIn_self_remove,hv2]
  rw [hcross] at hsum
  have hold := erase_charge_old G W hv
  change oldCharge G W X+(3-dIn G W v)=bDef G W at hold
  omega

/-- Specialization to exactly two original ports: a physical minimal
deficit-two carrier has two nonadjacent bivalents, cubic neighbors,
and a connected completion after every deletion of at most two sites. -/
theorem strict_two_completion [Fintype V] {G : SimpleGraph V}
    (hm : StrictSubDef G (univ : Finset V)) (hdef : bDef G univ=2) :
    ∃ s t : V,s≠t ∧ dIn G univ s=2 ∧ dIn G univ t=2 ∧ ¬G.Adj s t ∧
      (∀ v, G.Adj s v∨G.Adj t v→dIn G univ v=3) ∧
      ∀ D : Finset V,D.card≤2→∀ a b : V,a∉D→b∉D→
         (deleteSites (portClique G {s,t}) D).Reachable a b := by
  classical
  obtain ⟨s,t,hst,hP⟩ := card_eq_two.mp (strict_two_ports hm hdef)
  have hs : s∈(univ : Finset V).filter (fun v=>dIn G univ v=2) := by rw [hP];simp
  have ht : t∈(univ : Finset V).filter (fun v=>dIn G univ v=2) := by rw [hP];simp
  have hs2 := (mem_filter.mp hs).2
  have ht2 := (mem_filter.mp ht).2
  refine ⟨s,t,hst,hs2,ht2,strict_two_ports_nonadjacent hm hdef (mem_univ _) (mem_univ _) hs2 ht2,?_,?_⟩
  · intro v hv
    rcases hv with hv|hv
    · exact bivalent_neighbor_degree_three hm hdef (mem_univ _) (mem_univ _) hs2 hv
    · exact bivalent_neighbor_degree_three hm hdef (mem_univ _) (mem_univ _) ht2 hv
  · apply portClique_twoDeletionRoutes hm
    intro v hv
    have hv2 := strict_two_minDegree hm hdef v (mem_univ _)
    have hnot : dIn G univ v≠2 := by
      intro he
      have hmem : v∈(univ : Finset V).filter (fun v=>dIn G univ v=2) := mem_filter.mpr ⟨mem_univ _,he⟩
      exact hv (hP ▸ hmem)
    omega


/-- Exact deficit when the whole separating pair is absorbed into one shore. -/
theorem side_plus_boundary_charge {G : SimpleGraph V} {W A B D : Finset V}
    (h : ShoreSplit G W A B D) :
    bDef G (A∪D)=oldCharge G W A+
      ∑v∈D,(3-(dIn G A v+dIn G D v)) := by
  classical
  obtain ⟨hAW,hBW,hDW,_,_,hAB,hAD,hBD,hcover,hn⟩ := h
  have he : W\(A∪D)=B := by
    ext v
    simp only [mem_sdiff,mem_union]
    constructor
    · rintro ⟨hv,hnot⟩
      rcases mem_union.mp (hcover hv) with hU|hDv
      · rcases mem_union.mp hU with hA|hB
        · exact (hnot (Or.inl hA)).elim
        · exact hB
      · exact (hnot (Or.inr hDv)).elim
    · intro hv
      refine ⟨hBW hv,?_⟩
      rintro (hA|hD)
      · exact Finset.disjoint_left.mp hAB hA hv
      · exact Finset.disjoint_left.mp hBD hv hD
  unfold bDef oldCharge
  rw [sum_union hAD]
  congr 1
  · apply sum_congr rfl
    intro v hv
    have hp := dIn_partition G (union_subset hAW hDW) v
    rw [he,dIn_zero_of_no_adj G B v (fun w hw=>hn v hv w hw),add_zero] at hp
    rw [hp]
  · apply sum_congr rfl
    intro v hv
    rw [dIn_union_disjoint G hAD]

/-- The absorbed shore remains a proper nonempty set. -/
lemma side_plus_boundary_min {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (h : ShoreSplit G W A B D) :
    3≤bDef G (A∪D) := by
  obtain ⟨hAW,hBW,hDW,hA,hB,hAB,hAD,hBD,_,_⟩ := h
  apply hm (A∪D) (union_subset hAW hDW) (hA.mono subset_union_left)
  obtain ⟨w,hw⟩ := hB
  intro he
  have hmem : w∈A∪D := he.symm ▸ hBW hw
  rcases mem_union.mp hmem with ha|hd
  · exact Finset.disjoint_left.mp hAB ha hw
  · exact Finset.disjoint_left.mp hBD hw hd

lemma dIn_pair_adj (G : SimpleGraph V) {v w : V} (he : G.Adj v w) :
    dIn G {v,w} v=1 := by
  classical
  unfold dIn
  have heq : ({v,w}:Finset V).filter (fun a=>G.Adj v a)={w} := by
    ext a
    simp only [mem_insert,mem_singleton,mem_filter]
    constructor
    · rintro ⟨rfl|rfl,h⟩
      · exact (h.ne rfl).elim
      · rfl
    · rintro rfl
      exact ⟨Or.inr rfl,he⟩
  rw [heq,card_singleton]

/-- If the two separator vertices are adjacent, their unique edge pays
one unit each. The proper-shore minimality forces exactly one contact
from each separator vertex into either shore. -/
theorem adjacent_separator_contacts {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2)
    (h : ShoreSplit G W A B D) (hd : D.card≤2)
    {v w : V} (hv : v∈D) (hw : w∈D) (he : G.Adj v w) :
    dIn G A v=1 ∧ dIn G A w=1 := by
  classical
  obtain ⟨hc,hA,hB,hD,hwa,hwb⟩ := exact_two_cut_contacts hm hdef h hd
  have hpair : D={v,w} := by
    apply (eq_of_subset_of_card_le (insert_subset hv (singleton_subset_iff.mpr hw)) ?_).symm
    rw [hc]
    simp [he.ne]
  have hvw : dIn G D v=1 := by rw [hpair];exact dIn_pair_adj G he
  have hwv : dIn G D w=1 := by rw [hpair, pair_comm];exact dIn_pair_adj G he.symm
  have hweakv : v∈weakContacts G W A := hwa.symm ▸ hv
  have hweakw : w∈weakContacts G W A := hwa.symm ▸ hw
  have hcv := (mem_filter.mp hweakv).2
  have hcw := (mem_filter.mp hweakw).2
  have hmin := side_plus_boundary_min hm h
  rw [side_plus_boundary_charge h,hA,hpair,
    sum_insert (by simpa using he.ne),sum_singleton] at hmin
  rw [←hpair,hvw,hwv] at hmin
  omega

/-- Sharpen degree five to degree four: if the separator pair is adjacent,
both sites are cubic; if nonadjacent, each has at most four shore contacts. -/
theorem strict_two_cut_degree_four {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2)
    (h : ShoreSplit G W A B D) (hd : D.card≤2)
    {v w : V} (hv : v∈D) (hw : w∈D) (hne : v≠w) :
    dIn G W v≤4 ∧ (G.Adj v w→dIn G W v=3) := by
  classical
  obtain ⟨hc,_,_,_,_,_⟩ := exact_two_cut_contacts hm hdef h hd
  have hdegree := strict_two_cut_degree_bound hm hdef h hd v hv
  have hpair : D={v,w} := by
    apply (eq_of_subset_of_card_le (insert_subset hv (singleton_subset_iff.mpr hw)) ?_).symm
    rw [hc]
    simp [hne]
  have hcopy := h
  obtain ⟨hAW,hBW,hDW,_,_,hAB,hAD,hBD,hcover,_⟩ := h
  have heW : A∪B∪D=W := Subset.antisymm (union_subset (union_subset hAW hBW) hDW) hcover
  have hdis : Disjoint (A∪B) D := disjoint_union_left.mpr ⟨hAD,hBD⟩
  have heSum : dIn G W v=dIn G A v+dIn G B v+dIn G D v := by
    rw [←heW,dIn_union_disjoint G hdis,dIn_union_disjoint G hAB]
  have hcub : G.Adj v w→dIn G W v=3 := by
    intro he
    have ha := (adjacent_separator_contacts hm hdef hcopy hd hv hw he).1
    have hb := (adjacent_separator_contacts hm hdef (split_symm hcopy) hd hv hw he).1
    have hD : dIn G D v=1 := by rw [hpair];exact dIn_pair_adj G he
    omega
  refine ⟨?_,hcub⟩
  by_cases he : G.Adj v w
  · have := hcub he;omega
  · have hz : dIn G D v=0 := by
      apply dIn_zero_of_no_adj
      intro x hx
      rw [hpair] at hx
      simp only [mem_insert,mem_singleton] at hx
      rcases hx with rfl|rfl
      · exact fun h=>h.ne rfl
      · exact he
    obtain ⟨_,_,_,ha,_,hb⟩ := hdegree
    omega


/-- A non-singleton strict region of deficit three has no isolate or leaf:
deleting such a site would leave a proper region of deficit at most two. -/
theorem strict_three_minDegree {G : SimpleGraph V} {W : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=3) (hsize : 2≤W.card) :
    ∀ v∈W,2≤dIn G W v := by
  intro v hv
  by_contra! hlo
  let X := W.erase v
  have hX : X⊆W := erase_subset _ _
  have hc : X.card=W.card-1 := card_erase_of_mem hv
  have hne : X.Nonempty := card_pos.mp (by omega)
  have hp : X≠W := by
    intro he
    have hm : v∈X := by rw [he];exact hv
    exact notMem_erase v W hm
  have hmin := hm X hX hne hp
  have hdel := deletion_charge G hX
  have he : W\X={v} := by
    ext w
    simp only [mem_sdiff,X,mem_erase,mem_singleton]
    constructor
    · rintro ⟨hw,hn⟩
      by_contra! he
      exact hn ⟨he,hw⟩
    · rintro rfl
      exact ⟨hv,by simp⟩
  rw [he] at hdel
  have hcross : cross G {v} X=dIn G W v := by
    unfold cross
    simp [X,dIn_self_remove]
  rw [hcross] at hdel
  have hold := erase_charge_old G W hv
  change oldCharge G W X+(3-dIn G W v)=bDef G W at hold
  omega

theorem strict_three_ports {G : SimpleGraph V} {W : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=3) (hsize : 2≤W.card) :
    (W.filter (fun v=>dIn G W v=2)).card=3 := by
  classical
  have hc : (∑ v∈W,if dIn G W v=2 then (1:Nat) else 0)=(W.filter (fun v=>dIn G W v=2)).card := Finset.sum_boole (R:=ℕ) _ _
  rw [←hc]
  calc
    _ = bDef G W := by
      unfold bDef
      apply sum_congr rfl
      intro v hv
      have h := strict_three_minDegree hm hdef hsize v hv
      split_ifs <;> omega
    _ = 3 := hdef

/-- Every actual nonsingleton shore of a two-vertex separator yields
a proper exact three-defect paid cap. Unlike the two-edge-cut statement,
this allows two distinct deleted vertices with multiple contacts. -/
theorem two_cut_paid_cap {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2)
    (h : ShoreSplit G W A B D) (hd : D.card≤2) (ha2 : 2≤A.card) :
    let X := A∪paid G W A
    X⊆W ∧ X≠W ∧ bDef G X=3 ∧ StrictSubDef G X ∧
      (∀ v∈X,2≤dIn G X v) ∧ (X.filter (fun v=>dIn G X v=2)).card=3 := by
  classical
  let X := A∪paid G W A
  have ⟨hpaid,_⟩ := split_paid_weak h
  have ⟨hc,hA,hB,hD,hwa,hwb⟩ := exact_two_cut_contacts hm hdef h hd
  obtain ⟨hAW,hBW,hDW,ha,hb,hAB,hAD,hBD,hcover,hn⟩ := h
  have hXW : X⊆W := hpaid.trans (union_subset hAW hDW)
  have hXne : X.Nonempty := ha.mono subset_union_left
  have hXproper : X≠W := by
    obtain ⟨v,hv⟩ := hb
    intro he
    have hmem : v∈X := he.symm ▸ hBW hv
    rcases mem_union.mp (hpaid hmem) with ha|hd
    · exact Finset.disjoint_left.mp hAB ha hv
    · exact Finset.disjoint_left.mp hBD hv hd
  have hmin := hm X hXW hXne hXproper
  have hopt := optimized_deficit_union G W A hAW
  change bDef G X≤oldCharge G W A+(weakContacts G W A).card at hopt
  rw [hA,hwa,hc] at hopt
  have hdefX : bDef G X=3 := by omega
  have hmX : StrictSubDef G X := by
    intro S hSX hSn hSproper
    apply hm S (hSX.trans hXW) hSn
    intro he
    have hWS : W⊆X := he ▸ hSX
    exact hXproper (Subset.antisymm hXW hWS)
  have hsize : 2≤X.card := ha2.trans (card_le_card (subset_union_left : A⊆X))
  exact ⟨hXW,hXproper,hdefX,hmX,strict_three_minDegree hmX hdefX hsize,
    strict_three_ports hmX hdefX hsize⟩


/-- Exact raw contact budget, separated from absorption. -/
lemma raw_paid_cost (G : SimpleGraph V) {W U : Finset V} (hUW : U⊆W) :
    let P := paid G W U
    let X := U∪P
    cross G U (W\X)+(∑v∈P,(3-dIn G U v))=(weakContacts G W U).card := by
  classical
  let P := paid G W U
  let X := U∪P
  let C := W\X
  change cross G U C+(∑v∈P,(3-dIn G U v))=(weakContacts G W U).card
  rw [cross_comm]
  unfold cross
  have hC : C=(W\U).filter (fun v=>¬2≤dIn G U v) := by
    ext v
    simp only [C,X,P,paid,Finset.mem_sdiff,Finset.mem_union,Finset.mem_filter]
    tauto
  rw [hC]
  change (∑v∈(W\U).filter (fun v=>¬2≤dIn G U v),dIn G U v)+
    (∑v∈(W\U).filter (fun v=>2≤dIn G U v),(3-dIn G U v))=_
  rw [Finset.sum_filter,Finset.sum_filter,←Finset.sum_add_distrib]
  have he : (∑v∈W\U,((if ¬2≤dIn G U v then dIn G U v else 0)+(if 2≤dIn G U v then 3-dIn G U v else 0)))=
      ∑v∈W\U,if 1≤dIn G U v∧dIn G U v≤2 then 1 else 0 := by
    apply Finset.sum_congr rfl
    intro v hv
    split_ifs <;> omega
  rw [he]
  exact Finset.sum_boole (R:=ℕ) _ _

/-- If the optimized bound is tight, then every old lost incidence
is paid in full and every introduced site realizes its original
paid deficit. This is a pointwise certificate, not just an average. -/
theorem paid_zero_slack (G : SimpleGraph V) {W U : Finset V} (hUW : U⊆W)
    (htight : bDef G (U∪paid G W U)=oldCharge G W U+(weakContacts G W U).card) :
    let P := paid G W U
    let X := U∪P
    (∀ u∈U,3-dIn G X u=3-dIn G W u+dIn G (W\X) u)∧
      (∀ v∈P,3-dIn G X v=3-dIn G U v) := by
  classical
  let P := paid G W U
  let X := U∪P
  let C := W\X
  have hP : P⊆W\U := filter_subset _ _
  have hdis : Disjoint U P := by
    rw [Finset.disjoint_left]
    intro v hv hp
    exact (mem_sdiff.mp (hP hp)).2 hv
  have hXW : X⊆W := union_subset hUW (fun v hv=>(mem_sdiff.mp (hP hv)).1)
  have hOldPt : ∀v∈U,3-dIn G X v≤3-dIn G W v+dIn G C v := by
    intro v hv
    have h := dIn_partition G hXW v
    change dIn G X v+dIn G C v=dIn G W v at h
    omega
  have hNewPt : ∀v∈P,3-dIn G X v≤3-dIn G U v := fun v _=>by
    have hle := dIn_le G (subset_union_left : U⊆X) v
    change dIn G U v≤dIn G X v at hle
    omega
  have hOld := sum_le_sum hOldPt
  have hNew := sum_le_sum hNewPt
  have hcost := raw_paid_cost G hUW
  change cross G U C+(∑v∈P,(3-dIn G U v))=(weakContacts G W U).card at hcost
  change bDef G X=oldCharge G W U+(weakContacts G W U).card at htight
  unfold bDef at htight
  change (∑v∈U∪P,(3-dIn G X v))=_ at htight
  rw [sum_union hdis] at htight
  rw [sum_add_distrib] at hOld
  change (∑v∈U,(3-dIn G X v))≤oldCharge G W U+cross G U C at hOld
  have hOldEq : (∑v∈U,(3-dIn G X v))=(∑v∈U,(3-dIn G W v+dIn G C v)) := by
    rw [sum_add_distrib]
    change _=oldCharge G W U+cross G U C
    omega
  have hNewEq : (∑v∈P,(3-dIn G X v))=∑v∈P,(3-dIn G U v) := by omega
  constructor
  · exact (Finset.sum_eq_sum_iff_of_le hOldPt).mp hOldEq
  · exact (Finset.sum_eq_sum_iff_of_le hNewPt).mp hNewEq

/-- Paid-cap ports and omitted labels are physical, with no collision:
every paid boundary site remains bivalent, and any old site
losing an edge must originally be cubic and loses exactly one edge. -/
theorem paid_cap_port_exact {G : SimpleGraph V} {W A B D : Finset V}
    (hm : StrictSubDef G W) (hdef : bDef G W=2)
    (h : ShoreSplit G W A B D) (hd : D.card≤2) (ha2 : 2≤A.card) :
    let P := paid G W A
    let X := A∪P
    (∀ p∈P,dIn G X p=2)∧
      (∀ v∈A,1≤dIn G (W\X) v→dIn G W v=3∧dIn G (W\X) v=1∧dIn G X v=2) := by
  classical
  let P := paid G W A
  let X := A∪P
  have ⟨hXW,hXp,hdefX,hmX,hMinX,hPortsX⟩ := two_cut_paid_cap hm hdef h hd ha2
  change bDef G X=3 at hdefX
  obtain ⟨hc,hA,hB,hD,hwa,hwb⟩ := exact_two_cut_contacts hm hdef h hd
  have hsplit := h
  obtain ⟨hAW,_,_,_,_,_,_,_,_,_⟩ := h
  have htight : bDef G X=oldCharge G W A+(weakContacts G W A).card := by
    rw [hdefX,hA,hwa,hc]
  have ⟨hOld,hNew⟩ := paid_zero_slack G hAW htight
  change (∀u∈A,3-dIn G X u=3-dIn G W u+dIn G (W\X) u) at hOld
  change (∀v∈P,3-dIn G X v=3-dIn G A v) at hNew
  constructor
  · intro p hp
    have hpD : p∈D := by
      have hpaid := (split_paid_weak hsplit).1
      have hmem := hpaid (mem_union_right A hp)
      rcases mem_union.mp hmem with hA'|hD'
      · exact ((mem_sdiff.mp ((mem_filter.mp hp).1)).2 hA').elim
      · exact hD'
    have hpWeak : p∈weakContacts G W A := hwa.symm ▸ hpD
    have hle := (mem_filter.mp hpWeak).2.2
    have hge := (mem_filter.mp hp).2
    have hmin := hMinX p (mem_union_right A hp)
    change 2≤dIn G X p at hmin
    have hn := hNew p hp
    change dIn G X p=2
    omega
  · intro v hv hLost
    have he := hOld v hv
    have hpart := dIn_partition G hXW v
    change dIn G X v+dIn G (W\X) v=dIn G W v at hpart
    have hmin := hMinX v (mem_union_left P hv)
    change 2≤dIn G X v at hmin
    have hminW := strict_two_minDegree hm hdef v (hAW hv)
    change 1≤dIn G (W\X) v at hLost
    change dIn G W v=3∧dIn G (W\X) v=1∧dIn G X v=2
    omega

end Vivian267
