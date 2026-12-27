import VivianMovableRoutes264
namespace Vivian264
open SimpleGraph
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} {G : SimpleGraph V}
variable {u v w x y z s t : V}

/-- Choose an internal midpoint avoiding a forbidden *vertex*,
not just a forbidden index. Only injectivity on internal positions
is needed, so this applies to either a physical simple path or cycle. -/
theorem choose_physical_midpoint (D : G.Walk u v) (hl : 3≤D.length)
    (hInj : Set.InjOn D.getVert (Set.Ioo 0 D.length)) (forbidden : V) :
    ∃ i : Nat, 0 < i ∧ i < D.length ∧ D.getVert i ≠ forbidden ∧
       ((D.length-i)-i=1∨(D.length-i)-i=2∨i-(D.length-i)=1∨i-(D.length-i)=2) := by
  let a := (D.length-1)/2
  let b := D.length-a
  have h : 0<a∧a<D.length∧0<b∧b<D.length∧a<b∧(b-a=1∨b-a=2) := by
    dsimp [a,b]
    omega
  have he : D.getVert a≠D.getVert b := by
    intro he
    have hh := hInj (show a∈Set.Ioo 0 D.length from ⟨h.1,h.2.1⟩)
      (show b∈Set.Ioo 0 D.length from ⟨h.2.2.1,h.2.2.2.1⟩) he
    omega
  have hb : D.length-b=a := by dsimp [a,b];omega
  by_cases hfa:D.getVert a=forbidden
  · refine ⟨b,h.2.2.1,h.2.2.2.1,fun hfb=>he (hfa.trans hfb.symm),?_⟩
    rw [hb]
    exact Or.inr (Or.inr h.2.2.2.2.2)
  · refine ⟨a,h.1,h.2.1,hfa,?_⟩
    change b-a=1∨b-a=2∨a-b=1∨a-b=2
    exact h.2.2.2.2.2.elim Or.inl (fun h=>Or.inr (Or.inl h))

theorem path_takeUntil_index (D : G.Walk u v) (hD : D.IsPath) (i : Nat) (hi : i≤D.length) :
    (D.takeUntil (D.getVert i) (D.getVert_mem_support i)).length=i := by
  let hW := D.getVert_mem_support i
  have he := D.getVert_length_takeUntil hW
  exact hD.getVert_injOn (D.length_takeUntil_le_length hW) hi he

theorem path_reverse_takeUntil_index (D : G.Walk u v) (hD : D.IsPath)
    (i : Nat) (hi : i≤D.length) (hW : D.getVert i∈D.reverse.support) :
    (D.reverse.takeUntil (D.getVert i) hW).length=D.length-i := by
  have he : D.reverse.getVert (D.length-i)=D.getVert i := by
    rw [Walk.getVert_reverse]
    congr 1
    omega
  exact hD.reverse.getVert_injOn (D.reverse.length_takeUntil_le_length hW)
    (by simp) ((D.reverse.getVert_length_takeUntil hW).trans he.symm)

/-- Full long-strand configuration, including choice of an available
internal marked site and four *actual* simple path routes. If each
internal strand site is bivalent, the chosen site really is bivalent. -/
theorem long_strand_nonrigid_forbidden
    (T : G.Walk s z) (P : G.Walk z x) (Q : G.Walk x y) (R : G.Walk y z)
    (D : G.Walk x y)
    (hT : T.IsPath) (hP : P.IsPath) (hQ : Q.IsPath) (hR : R.IsPath)
    (hD : D.IsPath) (hLen : 3≤D.length)
    (hTP : MeetAt T P z) (hTR : MeetAt T R z) (hTQ : Apart T Q)
    (hTD : Apart T D)
    (hPQ : MeetAt P Q x) (hRQ : MeetAt R Q y)
    (hPD : MeetAt P D x) (hRD : MeetAt R D y)
    (hQD : ∀v∈Q.support,v∈D.support→v=x∨v=y)
    (forbidden : V) :
    ∃ i : Nat, 0 < i ∧ i < D.length ∧ D.getVert i ≠ forbidden ∧ D.getVert i ≠ s ∧
      (∀m : Nat,1<m→Nat.Coprime m 2→¬RigidAt G s (D.getVert i) m) := by
  classical
  obtain ⟨i,hi0,hi,havoid,hgap⟩ := choose_physical_midpoint D hLen
    (fun a ha b hb e=>hD.getVert_injOn (Nat.le_of_lt ha.2) (Nat.le_of_lt hb.2) e) forbidden
  let w := D.getVert i
  have hw : w∈D.support := D.getVert_mem_support i
  have hwr : w∈D.reverse.support := by simpa using hw
  have hwx : w≠x := fun h=>by have := (hD.getVert_eq_start_iff hi.le).mp h;omega
  have hwy : w≠y := fun h=>by have := (hD.getVert_eq_end_iff hi.le).mp h;omega
  have hws : w≠s := fun h=>hTD s T.start_mem_support (h ▸ hw)
  let A := D.takeUntil w hw
  let B := D.reverse.takeUntil w hwr
  have hA : A.IsPath := hD.takeUntil hw
  have hB : B.IsPath := hD.reverse.takeUntil hwr
  have hAy : y∉A.support := Walk.endpoint_notMem_support_takeUntil hD hw hwy.symm
  have hBx : x∉B.support := Walk.endpoint_notMem_support_takeUntil hD.reverse hwr hwx.symm
  have hAs : ∀v∈A.support,v∈D.support := fun v hv=>D.support_takeUntil_subset_support hw hv
  have hBs : ∀v∈B.support,v∈D.support := fun v hv=>by
    have h := D.reverse.support_takeUntil_subset_support hwr hv
    simpa using h
  have hAlen : A.length=i := path_takeUntil_index D hD i hi.le
  have hBlen : B.length=D.length-i := path_reverse_takeUntil_index D hD i hi.le hwr
  refine ⟨i,hi0,hi,havoid,hws,?_⟩
  intro m hm hc hRigid
  obtain ⟨hd,hd'⟩ := long_strand_forces_divisor T P Q R A B hT hP hQ hR hA hB
    hTP hTR hTQ
    (fun v hv ha=>hTD v hv (hAs v ha))
    (fun v hv hb=>hTD v hv (hBs v hb)) hPQ hRQ
    (fun v hv ha=>hPD v hv (hAs v ha))
    (fun v hv ha=>by rcases hQD v hv (hAs v ha) with he|he;exact he;exact False.elim (hAy (he ▸ ha)))
    (fun v hv hb=>hRD v hv (hBs v hb))
    (fun v hv hb=>by rcases hQD v hv (hBs v hb) with he|he;exact False.elim (hBx (he ▸ hb));exact he)
    (fun v hv ha=>hAy ((hRD v hv (hAs v ha)) ▸ ha))
    (fun v hv hb=>hBx ((hPD v hv (hBs v hb)) ▸ hb))
    m hRigid
  rw [hAlen,hBlen] at hd hd'
  rcases hgap with hg|hg|hg|hg
  · exact coprime_two_no_dyadic m 1 hm hc (by simpa [hg] using hd')
  · exact coprime_two_no_dyadic m 2 hm hc (by simpa [hg] using hd')
  · exact coprime_two_no_dyadic m 1 hm hc (by simpa [hg] using hd)
  · exact coprime_two_no_dyadic m 2 hm hc (by simpa [hg] using hd)

/-- Short physical cross strand of length one or two rules out every
nontrivial odd common modulus for the fixed trial endpoints. -/
theorem short_cross_nonrigid
    (T : G.Walk s u) (U : G.Walk v t)
    (P : G.Walk u x) (Q : G.Walk x v)
    (R : G.Walk u y) (S : G.Walk y v) (C : G.Walk x y)
    (hT : T.IsPath) (hU : U.IsPath) (hP : P.IsPath) (hQ : Q.IsPath)
    (hR : R.IsPath) (hS : S.IsPath) (hC : C.IsPath)
    (hcLen : C.length=1∨C.length=2)
    (hPQ : MeetAt P Q x) (hRS : MeetAt R S y)
    (hPC : MeetAt P C x) (hCS : MeetAt C S y)
    (hRC : MeetAt R C y) (hCQ : MeetAt C Q x)
    (hPS : Apart P S) (hRQ : Apart R Q)
    (hTP : MeetAt T P u) (hTR : MeetAt T R u)
    (hTQ : Apart T Q) (hTS : Apart T S) (hTC : Apart T C)
    (hQU : MeetAt Q U v) (hSU : MeetAt S U v)
    (hPU : Apart P U) (hRU : Apart R U) (hCU : Apart C U) (hTU : Apart T U)
    (m : Nat) (hm : 1<m) (hc : Nat.Coprime m 2) : ¬RigidAt G s t m := by
  intro hr
  have h := cross_strand_forces_divisor T U P Q R S C hT hU hP hQ hR hS hC
    hPQ hRS hPC hCS hRC hCQ hPS hRQ hTP hTR hTQ hTS hTC hQU hSU hPU hRU hCU hTU m hr
  rcases hcLen with he|he
  · exact coprime_two_no_dyadic m 1 hm hc (by simpa [he] using h)
  · exact coprime_two_no_dyadic m 2 hm hc (by simpa [he] using h)

theorem cycle_nonrigid_forbidden (C : G.Walk s s) (hc : C.IsCycle) (forbidden : V) :
    ∃ i : Nat, 0 < i ∧ i < C.length ∧ C.getVert i ≠ forbidden ∧ C.getVert i ≠ s ∧
      (∀m : Nat,1<m→Nat.Coprime m 2→¬RigidAt G s (C.getVert i) m) := by
  classical
  obtain ⟨i,hi0,hi,havoid,hgap⟩ := choose_physical_midpoint C hc.three_le_length
    (fun a ha b hb he=>hc.getVert_injOn' ha.2 hb.2 he) forbidden
  let w := C.getVert i
  have hw : w∈C.support := C.getVert_mem_support i
  have hwr : w∈C.reverse.support := by simpa using hw
  have hws : w≠s := fun h=>by rcases (hc.getVert_endpoint_iff hi.le).mp h with h|h <;> omega
  let A := C.takeUntil w hw
  let B := C.reverse.takeUntil w hwr
  have hA : A.IsPath := hc.isPath_takeUntil hw
  have hB : B.IsPath := hc.reverse.isPath_takeUntil hwr
  have hAlen : A.length=i := by
    have hle := C.length_takeUntil_le_length hw
    have hget := C.getVert_length_takeUntil hw
    have hpos : 0<A.length := by
      by_contra h
      have hz : A.length=0 := by omega
      rw [hz,Walk.getVert_zero] at hget
      exact hws hget.symm
    exact hc.getVert_injOn ⟨hpos,hle⟩ ⟨hi0,hi.le⟩ hget
  have hBlen : B.length=C.length-i := by
    have hle := C.reverse.length_takeUntil_le_length hwr
    have hget := C.reverse.getVert_length_takeUntil hwr
    have hpos : 0<B.length := by
      by_contra h
      have hz : B.length=0 := by omega
      rw [hz,Walk.getVert_zero] at hget
      exact hws hget.symm
    have he : C.reverse.getVert (C.length-i)=w := by
      rw [Walk.getVert_reverse]
      congr 1
      omega
    exact hc.reverse.getVert_injOn ⟨hpos,hle⟩ ⟨by omega,by simp⟩ (hget.trans he.symm)
  refine ⟨i,hi0,hi,havoid,hws,?_⟩
  intro m hm hcop hRigid
  have h := hRigid A B hA hB
  have hd := h.symm.dvd'
  have hd' := h.dvd'
  rw [hAlen,hBlen] at hd hd'
  rcases hgap with hg|hg|hg|hg
  · rw [hg] at hd';exact (not_le.mpr hm) (Nat.le_of_dvd (by decide) hd')
  · exact coprime_two_no_dyadic m 1 hm hcop (by simpa [hg] using hd')
  · rw [hg] at hd;exact (not_le.mpr hm) (Nat.le_of_dvd (by decide) hd)
  · exact coprime_two_no_dyadic m 1 hm hcop (by simpa [hg] using hd)

#print axioms long_strand_nonrigid_forbidden
#print axioms short_cross_nonrigid
#print axioms cycle_nonrigid_forbidden
end Vivian264
