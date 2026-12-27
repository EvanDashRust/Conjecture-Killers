import VivianCleanFiveLinkage

namespace Erdos64Vivian
open SimpleGraph Finset TheoremC
open scoped Classical BigOperators
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Between non-dummy vertices the dedicated network has no extra edges. -/
theorem dedicated_edge_to_physical (G : SimpleGraph V) (s e : Fin 5→V)
    (hsep : ∀i j,s i≠e j) {u v : V}
    (hu : ∀i,u≠s i) (hv : ∀i,v≠s i)
    (h : (dedicatedGateGraph G s e hsep).Adj u v) : G.Adj u v := by
  rcases h with ⟨_,_,h⟩ | ⟨i,hi,_⟩ | ⟨i,hi,_⟩
  · exact h
  · exact (hu i hi).elim
  · exact (hv i hi).elim

/-- A routing walk avoiding dummy labels is a physical walk with identical
support and length. -/
theorem lift_dedicated_tail (G : SimpleGraph V) (s e : Fin 5→V)
    (hsep : ∀i j,s i≠e j) {u v : V}
    (p : (dedicatedGateGraph G s e hsep).Walk u v)
    (h : ∀z∈p.support,∀i,z≠s i) :
    ∃q : G.Walk u v,q.support=p.support ∧ q.length=p.length := by
  induction p with
  | nil => exact ⟨.nil,rfl,rfl⟩
  | @cons u v w ha rest ih =>
    have hu := h u (by simp)
    have hv := h v (by
      simp only [SimpleGraph.Walk.support_cons,List.mem_cons]
      exact Or.inr rest.start_mem_support)
    have haG := dedicated_edge_to_physical G s e hsep hu hv ha
    have hrest : ∀z∈rest.support,∀i,z≠s i := by
      intro z hz i
      exact h z (by simp only [SimpleGraph.Walk.support_cons,List.mem_cons];exact Or.inr hz) i
    obtain ⟨q,hq,hl⟩ := ih hrest
    exact ⟨.cons haG q,by simp [SimpleGraph.Walk.support_cons,hq],
      by simp [SimpleGraph.Walk.length_cons,hl]⟩

/-- Replacing the dummy edge by its real center-to-exit edge preserves a
simple path's length and identical physical tail. -/
theorem replace_dummy_start (G : SimpleGraph V) (s e : Fin 5→V)
    (hsep : ∀i j,s i≠e j) (hinj : Function.Injective s)
    (i : Fin 5) (center target : V)
    (p : (dedicatedGateGraph G s e hsep).Walk (s i) target)
    (hp : p.IsPath) (hlen : 1≤p.length)
    (hphysical : G.Adj center (e i))
    (hother : ∀z∈p.support,z≠s i→∀j,z≠s j)
    (hcenter : ∀z∈p.support,z≠s i→z≠center) :
    ∃q : G.Walk center target,q.IsPath ∧ q.length=p.length ∧
      q.support = center :: p.support.tail := by
  cases p with
  | nil => simp at hlen
  | @cons u v w ha rest =>
    have hnd := List.nodup_cons.mp hp.support_nodup
    have hvn : v≠s i := by
      intro he
      exact hnd.1 (he ▸ rest.start_mem_support)
    have hvall : ∀ j, v ≠ s j := hother v (List.mem_cons_of_mem _ rest.start_mem_support) hvn
    have hvphys : v=e i := by
      rcases ha with ⟨hn,_,_⟩ | ⟨j,hj,he⟩ | ⟨j,hj,he⟩
      · exact (hn i rfl).elim
      · have hij := hinj hj
        subst j
        exact he
      · exact (hvall j hj).elim
    have htail : ∀z∈rest.support,∀j,z≠s j := by
      intro z hz j
      have hzn : z≠s i := fun he=>hnd.1 (he ▸ hz)
      exact hother z (List.mem_cons_of_mem _ hz) hzn j
    obtain ⟨q,hqs,hql⟩ := lift_dedicated_tail G s e hsep rest htail
    have hqp : q.IsPath := by
      apply SimpleGraph.Walk.IsPath.mk'
      rw [hqs]
      exact hnd.2
    have hcentNot : center∉q.support := by
      rw [hqs]
      intro hz
      have hzn : center≠s i := fun he=>hnd.1 (he ▸ hz)
      exact hcenter center (List.mem_cons_of_mem _ hz) hzn rfl
    have hc : G.Adj center v := hvphys.symm ▸ hphysical
    refine ⟨.cons hc q,?_ ,?_,?_⟩
    · apply SimpleGraph.Walk.IsPath.mk'
      exact List.nodup_cons.mpr ⟨hcentNot,hqp.support_nodup⟩
    · simp [SimpleGraph.Walk.length_cons,hql]
    · simp [SimpleGraph.Walk.support_cons,hqs]

#print axioms lift_dedicated_tail
#print axioms replace_dummy_start

lemma tail_mem_support_not_start {G : SimpleGraph V} {u v : V} {p : G.Walk u v}
    (hp : p.IsPath) {z : V} (hz : z∈p.support.tail) :
    z∈p.support ∧ z≠u := by
  cases p with
  | nil => simp at hz
  | cons a r =>
    simp only [SimpleGraph.Walk.support_cons,List.tail_cons] at hz
    exact ⟨List.mem_cons_of_mem _ hz,fun he => (List.nodup_cons.mp hp.support_nodup).1 (he ▸ hz)⟩

/-- Five extracted routing paths become five physical simple stems. The
only allowed stem intersections are their prescribed common centers. -/
theorem physical_five_paths_from_flow
    (G : SimpleGraph V) (s e center : Fin 5→V)
    (hsep : ∀i j,s i≠e j) (hinj : Function.Injective s)
    (Ord : Finset V) (T : Fin 5→Finset V)
    (F : Flow01 (dedicatedGateGraph G s e hsep) Ord (fun i=>{s i}) T)
    (hval : F.val=5)
    (hOrd : ∀v∈Ord,∀i,v≠s i)
    (hTOrd : ∀q,Disjoint (T q) Ord)
    (hTlabels : ∀q v,v∈T q→∀i,v≠s i)
    (hTdisj : ∀q r,q≠r→Disjoint (T q) (T r))
    (hcenterOrd : ∀i,center i∉Ord)
    (hcenterT : ∀i q,center i∉T q)
    (hphys : ∀i,G.Adj (center i) (e i)) :
    ∃ (perm : Equiv.Perm (Fin 5)) (tPt : Fin 5→V)
      (stems : ∀i : Fin 5,G.Walk (center i) (tPt i)),
        (∀ i,tPt i∈T (perm i)) ∧
        (∀ i,(stems i).IsPath) ∧
        (∀ i,2≤(stems i).length) ∧
        (∀ i z,z∈(stems i).support→z≠center i→z≠tPt i→z∈Ord) ∧
        (∀ i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→
          z=center i∧z=center j) ∧
        (∑ i : Fin 5,(stems i).length)≤F.arcs.card := by
  classical
  have hSOrd : ∀i,Disjoint ({s i}:Finset V) Ord := by
    intro i
    rw [Finset.disjoint_left]
    intro v hv ho
    exact hOrd v ho i (Finset.mem_singleton.mp hv)
  have hST : ∀i q,Disjoint ({s i}:Finset V) (T q) := by
    intro i q
    rw [Finset.disjoint_left]
    intro v hv ht
    exact hTlabels q v ht i (Finset.mem_singleton.mp hv)
  have hSS : ∀i j,i≠j→Disjoint ({s i}:Finset V) {s j} := by
    intro i j hij
    rw [Finset.disjoint_left]
    intro v hv hw
    exact hij (hinj ((Finset.mem_singleton.mp hv).symm.trans (Finset.mem_singleton.mp hw)))
  obtain ⟨perm,sp,tp,p,hsp,htp,hpath,hlen,hint,hdisj,hsum⟩ :=
    F.extract_graph_paths hval hSOrd hTOrd hST hSS hTdisj
  have hspEq : sp=s := funext (fun i => Finset.mem_singleton.mp (hsp i))
  subst sp
  have htailOrdT : ∀i z,z∈(p i).support→z≠s i→z=tp i∨z∈Ord := by
    intro i z hz hn
    by_cases ht : z=tp i
    · exact Or.inl ht
    · exact Or.inr (hint i z hz hn ht)
  have htailLabels : ∀i z,z∈(p i).support→z≠s i→∀j,z≠s j := by
    intro i z hz hn j
    rcases htailOrdT i z hz hn with he | ho
    · exact he.symm ▸ hTlabels (perm i) (tp i) (htp i) j
    · exact hOrd z ho j
  have htailCenters : ∀i z,z∈(p i).support→z≠s i→∀j,z≠center j := by
    intro i z hz hn j he
    rcases htailOrdT i z hz hn with ht | ho
    · exact hcenterT j (perm i) ((ht.symm.trans he) ▸ htp i)
    · exact hcenterOrd j (he ▸ ho)
  have hex : ∀i,∃ q : G.Walk (center i) (tp i),q.IsPath ∧
      q.length=(p i).length ∧ q.support=center i::(p i).support.tail := by
    intro i
    exact replace_dummy_start G s e hsep hinj i (center i) (tp i) (p i)
      (hpath i) (by have h:=hlen i;omega) (hphys i) (htailLabels i)
      (fun z hz hn => htailCenters i z hz hn i)
  choose q hqP hqL hqS using hex
  refine ⟨perm,tp,q,htp,hqP,fun i=>by rw [hqL];exact hlen i,?_,?_,?_⟩
  · intro i z hz hc ht
    rw [hqS i,List.mem_cons] at hz
    have hzTail := hz.resolve_left hc
    have htail := tail_mem_support_not_start (hpath i) hzTail
    exact hint i z htail.1 htail.2 ht
  · intro i j hij z hzi hzj
    rw [hqS i,List.mem_cons] at hzi
    rw [hqS j,List.mem_cons] at hzj
    rcases hzi with hci | hti <;> rcases hzj with hcj | htj
    · exact ⟨hci,hcj⟩
    · have hj := tail_mem_support_not_start (hpath j) htj
      exact (htailCenters j z hj.1 hj.2 i hci).elim
    · have hi := tail_mem_support_not_start (hpath i) hti
      exact (htailCenters i z hi.1 hi.2 j hcj).elim
    · have hi := tail_mem_support_not_start (hpath i) hti
      have hj := tail_mem_support_not_start (hpath j) htj
      exact (hdisj i j hij z hi.1 hj.1).elim
  · simpa only [hqL] using hsum

#print axioms physical_five_paths_from_flow
/-- Full conditional clean-source linkage: given the explicitly stated
pruned-core/reservoir/source-interface data, either extract five genuine
physical stems, or exhibit a small cyclic shore through the centers.
No artificial edge appears in the conclusion. -/
theorem clean_physical_five_stems_or_shore
    (G : SimpleGraph V) (s e center : Fin 5→V)
    (hsep : ∀i j,s i≠e j) (hinj : Function.Injective s)
    (W Ord : Finset V) (T : Fin 5→Finset V)
    (D : CleanLinkageData G (dedicatedGateGraph G s e hsep) W Ord (fun i=>{s i}) T)
    (hOrd : ∀v∈Ord,∀i,v≠s i)
    (hTOrd : ∀q,Disjoint (T q) Ord)
    (hTlabels : ∀q v,v∈T q→∀i,v≠s i)
    (hTdisj : ∀q r,q≠r→Disjoint (T q) (T r))
    (hcenterOrd : ∀i,center i∉Ord)
    (hcenterT : ∀i q,center i∉T q)
    (hphys : ∀i,G.Adj (center i) (e i)) :
    (∃ (perm : Equiv.Perm (Fin 5)) (tPt : Fin 5→V)
      (stems : ∀i : Fin 5,G.Walk (center i) (tPt i)),
        (∀ i,tPt i∈T (perm i)) ∧
        (∀ i,(stems i).IsPath) ∧
        (∀ i,2≤(stems i).length) ∧
        (∀ i z,z∈(stems i).support→z≠center i→z≠tPt i→z∈Ord) ∧
        (∀ i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→
          z=center i∧z=center j) ∧
        (∑ i : Fin 5,(stems i).length)≤5*augmentationBudget W.card)
    ∨ SmallCyclicShore G D.C := by
  rcases clean_five_linkage_or_shore D with ⟨F,_,hval,hcost⟩ | hshore
  · obtain ⟨perm,tp,q,ht,hp,hl,hi,hd,hsum⟩ :=
      physical_five_paths_from_flow G s e center hsep hinj Ord T F hval hOrd hTOrd
        hTlabels hTdisj hcenterOrd hcenterT hphys
    exact Or.inl ⟨perm,tp,q,ht,hp,hl,hi,hd,le_trans hsum hcost⟩
  · exact Or.inr hshore

#print axioms clean_physical_five_stems_or_shore
end Erdos64Vivian
