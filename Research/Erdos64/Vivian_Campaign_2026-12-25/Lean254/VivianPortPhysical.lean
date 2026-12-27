import VivianPortStall
namespace VivianPortFlow
open SimpleGraph Finset TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 2000000
variable {V : Type*} [Fintype V] [DecidableEq V] {portCount : Nat} [NeZero portCount]
theorem dedicated_edge_to_physical (G : SimpleGraph V) (s e : Fin portCount→V)
    (hsep : ∀i j,s i≠e j) {u v : V}
    (hu : ∀i,u≠s i) (hv : ∀i,v≠s i)
    (h : (dedicatedGateGraph G s e hsep).Adj u v) : G.Adj u v := by
  rcases h with ⟨_,_,h⟩ | ⟨i,hi,_⟩ | ⟨i,hi,_⟩
  · exact h
  · exact (hu i hi).elim
  · exact (hv i hi).elim

/-- A routing walk avoiding dummy labels is a physical walk with identical
support and length. -/
theorem lift_dedicated_tail (G : SimpleGraph V) (s e : Fin portCount→V)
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
theorem replace_dummy_start (G : SimpleGraph V) (s e : Fin portCount→V)
    (hsep : ∀i j,s i≠e j) (hinj : Function.Injective s)
    (i : Fin portCount) (center target : V)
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
theorem physical_port_paths_from_flow
    (G : SimpleGraph V) (s e center : Fin portCount→V)
    (hsep : ∀i j,s i≠e j) (hinj : Function.Injective s)
    (Ord : Finset V) (T : Fin portCount→Finset V)
    (F : Flow01 (dedicatedGateGraph G s e hsep) Ord (fun i=>{s i}) T)
    (hval : F.val=portCount)
    (hOrd : ∀v∈Ord,∀i,v≠s i)
    (hTOrd : ∀q,Disjoint (T q) Ord)
    (hTlabels : ∀q v,v∈T q→∀i,v≠s i)
    (hTdisj : ∀q r,q≠r→Disjoint (T q) (T r))
    (hcenterOrd : ∀i,center i∉Ord)
    (hcenterT : ∀i q,center i∉T q)
    (hphys : ∀i,G.Adj (center i) (e i)) :
    ∃ (perm : Equiv.Perm (Fin portCount)) (tPt : Fin portCount→V)
      (stems : ∀i : Fin portCount,G.Walk (center i) (tPt i)),
        (∀ i,tPt i∈T (perm i)) ∧
        (∀ i,(stems i).IsPath) ∧
        (∀ i,2≤(stems i).length) ∧
        (∀ i z,z∈(stems i).support→z≠center i→z≠tPt i→z∈Ord) ∧
        (∀ i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→
          z=center i∧z=center j) ∧
        (∑ i : Fin portCount,(stems i).length)≤F.arcs.card := by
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

#print axioms physical_port_paths_from_flow
/-- Full conditional clean-source linkage: given the explicitly stated
pruned-core/reservoir/source-interface data, either extract five genuine
physical stems, or exhibit a small cyclic shore through the centers.
No artificial edge appears in the conclusion. -/
theorem clean_connected_physical_port_stems_or_shore
    (G : SimpleGraph V) (s e center : Fin portCount→V)
    (hsep : ∀i j,s i≠e j) (hinj : Function.Injective s)
    (W Ord : Finset V) (T : Fin portCount→Finset V)
    (D : PortLinkageData G (dedicatedGateGraph G s e hsep) W Ord (fun i=>{s i}) T)
    (hconn : RootedConnected G D.C D.b)
    (hOrd : ∀v∈Ord,∀i,v≠s i)
    (hTOrd : ∀q,Disjoint (T q) Ord)
    (hTlabels : ∀q v,v∈T q→∀i,v≠s i)
    (hTdisj : ∀q r,q≠r→Disjoint (T q) (T r))
    (hcenterOrd : ∀i,center i∉Ord)
    (hcenterT : ∀i q,center i∉T q)
    (hphys : ∀i,G.Adj (center i) (e i)) :
    (∃ (perm : Equiv.Perm (Fin portCount)) (tPt : Fin portCount→V)
      (stems : ∀i : Fin portCount,G.Walk (center i) (tPt i)),
        (∀ i,tPt i∈T (perm i)) ∧
        (∀ i,(stems i).IsPath) ∧
        (∀ i,2≤(stems i).length) ∧
        (∀ i z,z∈(stems i).support→z≠center i→z≠tPt i→z∈Ord) ∧
        (∀ i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→
          z=center i∧z=center j) ∧
        (∑ i : Fin portCount,(stems i).length)≤portCount*augmentationBudget W.card)
    ∨ SmallerConnectedShore G D.R D.C D.b portCount := by
  rcases clean_connected_port_linkage_or_shore D hconn with ⟨F,_,hval,hcost⟩ | hshore
  · obtain ⟨perm,tp,q,ht,hp,hl,hi,hd,hsum⟩ :=
      physical_port_paths_from_flow G s e center hsep hinj Ord T F hval hOrd hTOrd
        hTlabels hTdisj hcenterOrd hcenterT hphys
    exact Or.inl ⟨perm,tp,q,ht,hp,hl,hi,hd,le_trans hsum hcost⟩
  · exact Or.inr hshore

theorem reservoir_connected_port_stems
    (G : SimpleGraph V) {W X R : Finset V}
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    (hX : (X.card:ℝ) ≤ (L W.card:ℝ)^40)
    (hP : ((RS.allVerts ∪ X).card:ℝ) ≤ (L W.card:ℝ)^150)
    (hR : R ⊆ pruneE G W (RS.allVerts ∪ X))
    (hExp : ∀ A ⊆ R, s₀ ≤ A.card → A.card ≤ M W.card → K < (extN G R A).card)
    (tgt : Fin portCount→Fin (tRes W.card)) (htgt : Function.Injective tgt)
    (spare : Fin (tRes W.card)) (hspare : ∀i,spare≠tgt i)
    (C : Finset V) (b : V) (radius : Nat) (hm : portCount≤5)
    (hCsize : 3≤C.card) (hCmax : C.card≤5354)
    (hBackBudget : (L W.card:ℝ)^40+5358<ν W.card*(B W.card:ℝ)/4)
    (hconn : RootedConnected G C b)
    (hcut : (orientedCut G C).card=portCount)
    (hcenter : ∀v∈C,∃p : G.Walk b v,p.length≤radius)
    (hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+radius+1)→v∈R∧G.degree v=3) :
    SmallerConnectedShore G R C b portCount ∨
    (∃ (center e : Fin portCount→V) (perm : Equiv.Perm (Fin portCount)) (tp : Fin portCount→V)
      (stems : ∀i : Fin portCount,G.Walk (center i) (tp i)),
      Function.Injective (fun i=>(center i,e i)) ∧
      (∀i,(center i,e i)∈orientedCut G C) ∧
      (∀v∈orientedCut G C,∃i,(center i,e i)=v) ∧
      (∀i,tp i∈(RS.res (tgt (perm i))).verts) ∧
      (∀i,(stems i).IsPath) ∧
      (∀i,2≤(stems i).length) ∧
      (∀i z,z∈(stems i).support→z≠center i→z≠tp i→
        z∈W \ (X∪RS.allVerts∪C)) ∧
      (∀i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→z=center i∧z=center j) ∧
      (∑i : Fin portCount,(stems i).length)≤portCount*augmentationBudget W.card) := by
  classical
  let P₀ := RS.allVerts ∪ X
  let T : Fin portCount→Finset V := fun i=>(RS.res (tgt i)).verts
  let Pq : Fin portCount→Finset V := fun q=>(Finset.univ.erase (tgt q)).biUnion (fun i=>(RS.res i).verts)
  let Ord := W \ (X∪RS.allVerts∪C)
  have hE := (pruneE_spec G W P₀ hW hOk hP).1
  have hRW : R⊆W := hR.trans (hE.trans Finset.sdiff_subset)
  have hRnot : ∀v∈R,v∉RS.allVerts ∧ v∉X := by
    intro v hv
    simpa [P₀,not_or] using (Finset.mem_sdiff.mp (hE (hR hv))).2
  have hRes : ∀j, (RS.res j).verts⊆RS.allVerts := by
    intro j v hv
    exact Finset.mem_biUnion.mpr ⟨j,Finset.mem_univ _,hv⟩
  have hB : 5≤B W.card := by
    unfold B
    have h := hOk.L_ge
    exact le_trans (by decide : 5≤100^100) (Nat.pow_le_pow_left (by omega : 100≤L W.card) _)
  have hspCard : 5≤(RS.res spare).verts.card := by rw [(RS.res spare).card_eq];exact hB
  have hRproper : R.card<W.card := by
    apply Finset.card_lt_card
    apply Finset.ssubset_iff_subset_ne.mpr
    refine ⟨hRW,?_⟩
    intro he
    obtain ⟨v,hv⟩ := Finset.card_pos.mp (by omega : 0<(RS.res spare).verts.card)
    exact (hRnot v (he ▸ (RS.res spare).verts_sub_W hv)).1 (hRes spare hv)
  have hC : C⊆R := by
    intro v hv
    obtain ⟨p,hp⟩ := hcenter v hv
    exact (hball v ⟨p,by omega⟩).1
  have hCdeg : ∀v∈C,G.degree v=3 := by
    intro v hv
    obtain ⟨p,hp⟩ := hcenter v hv
    exact (hball v ⟨p,by omega⟩).2
  have hbd : ∀v∈vertexBoundary G C,v∈R∧G.degree v=3 := by
    intro v hv
    obtain ⟨_,u,hu,huv⟩ := mem_vertexBoundary.mp hv
    obtain ⟨p,hp⟩ := hcenter u hu
    refine hball v ⟨p.append (.cons huv .nil),?_⟩
    simp [SimpleGraph.Walk.length_append]
    have hs : 1≤s₀ := by decide
    omega
  let equiv := Finset.equivFinOfCardEq hcut
  let centers : Fin portCount→(V×V) := fun i=>(equiv.symm i).val
  let center : Fin portCount→V := fun i=>(centers i).1
  let e : Fin portCount→V := fun i=>(centers i).2
  have heInj : Function.Injective (fun i=>(center i,e i)) := by
    intro i j he
    apply equiv.symm.injective
    apply Subtype.ext
    exact he
  have hExit : ∀i,(center i,e i)∈orientedCut G C := fun i=>(equiv.symm i).property
  have hExitSurj : ∀v∈orientedCut G C,∃i,(center i,e i)=v := by
    intro v hv
    exact ⟨equiv ⟨v,hv⟩,by simp [center,e,centers]⟩
  have heB : ∀i,e i∈vertexBoundary G C := by
    intro i
    obtain ⟨hu,hn,ha⟩ := mem_orientedCut.mp (hExit i)
    exact mem_vertexBoundary.mpr ⟨hn,center i,hu,ha⟩
  have heSurj : ∀v∈vertexBoundary G C,∃i,e i=v := by
    intro v hv
    obtain ⟨hn,u,hu,ha⟩ := mem_vertexBoundary.mp hv
    obtain ⟨i,hi⟩ := hExitSurj (u,v) (mem_orientedCut.mpr ⟨hu,hn,ha⟩)
    exact ⟨i,congrArg Prod.snd hi⟩
  have hcenterProp : ∀i,center i∈C∧G.Adj (center i) (e i) :=
    fun i=>⟨(mem_orientedCut.mp (hExit i)).1,(mem_orientedCut.mp (hExit i)).2.2⟩
  obtain ⟨Ds,hDs,hDsCard⟩ := Finset.exists_subset_card_eq (show portCount≤(RS.res spare).verts.card by omega)
  let deq := Finset.equivFinOfCardEq hDsCard
  let s : Fin portCount→V := fun i=>(deq.symm i).val
  have hsInj : Function.Injective s := fun i j h=>deq.symm.injective (Subtype.ext h)
  have hsRes : ∀i,s i∈(RS.res spare).verts := fun i=>hDs (deq.symm i).property
  have hOrdLabel : ∀v∈Ord,∀i,v≠s i := by
    intro v hv i heq
    exact (Finset.mem_sdiff.mp hv).2 (Finset.mem_union_left _ (Finset.mem_union_right _ (heq.symm ▸ hRes spare (hsRes i))))
  have heOrd : ∀i,e i∈Ord := by
    intro i
    have her := (hbd (e i) (heB i)).1
    exact Finset.mem_sdiff.mpr ⟨hRW her,by
      simp only [Finset.mem_union,not_or]
      exact ⟨⟨(hRnot _ her).2,(hRnot _ her).1⟩,(mem_vertexBoundary.mp (heB i)).1⟩⟩
  have hsep : ∀i j,s i≠e j := fun i j h=>hOrdLabel _ (heOrd j) i h.symm
  let Hnet := dedicatedGateGraph G s e hsep
  have hTOrd : ∀q,Disjoint (T q) Ord := by
    intro q
    rw [Finset.disjoint_left]
    intro v hv hvo
    exact (Finset.mem_sdiff.mp hvo).2 (Finset.mem_union_left _ (Finset.mem_union_right _ (hRes _ hv)))
  have hTlabels : ∀q v,v∈T q→∀i,v≠s i := by
    intro q v hv i h
    exact (Finset.disjoint_left.mp (RS.disjoint spare (tgt q) (hspare q)) (h ▸ hsRes i) hv)
  have hCT : ∀q,Disjoint C (T q) := by
    intro q
    rw [Finset.disjoint_left]
    intro v hvC hvT
    exact (hRnot v (hC hvC)).1 (hRes _ hvT)
  have hCO : Disjoint C Ord := by
    rw [Finset.disjoint_left]
    intro v hvC hvO
    exact (Finset.mem_sdiff.mp hvO).2 (Finset.mem_union_right _ hvC)
  let data : PortLinkageData G Hnet W Ord (fun i=>{s i}) T :=
    { R := R, C := C, X := X, P₀ := P₀, Pq := Pq, b := b, radius := radius, hPortMax := hm
      hW := hW, hOk := hOk, hP₀ := hP
      hPq := fun q=>(reservoir_backward_pruning G hOk RS (tgt q)).1
      hR := hR, hRsmall := hRproper, hC := hC
      hCsize := hCsize, hCmax := hCmax, hBackBudget := hBackBudget, hX := hX, hRexp := hExp
      hE₀ := by
        intro v hv
        rcases Finset.mem_sdiff.mp (hE hv) with ⟨hw,hn⟩
        by_cases hc : v∈C
        · exact Finset.mem_union_left _ hc
        · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hw,by simpa [P₀,not_or, and_comm, and_left_comm] using And.intro hn hc⟩)
      hEq := by
        intro q v hv
        have hh := (pruneE_spec G W (Pq q) hW hOk (reservoir_backward_pruning G hOk RS (tgt q)).1).1 hv
        rcases Finset.mem_sdiff.mp hh with ⟨hw,hn⟩
        by_cases hx : v∈X
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_left _ hx))
        by_cases hc : v∈C
        · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_union_right _ hc))
        by_cases hr : v∈RS.allVerts
        · obtain ⟨j,hj,hvj⟩ := Finset.mem_biUnion.mp hr
          have hjq : j=tgt q := by
            by_contra hneq
            exact hn (Finset.mem_biUnion.mpr ⟨j,Finset.mem_erase.mpr ⟨hneq,hj⟩,hvj⟩)
          subst j; exact Finset.mem_union_right _ hvj
        · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hw,by simp [hx,hc,hr]⟩))
      hhalf := fun q=>(reservoir_backward_pruning G hOk RS (tgt q)).2
      hE₀T := by
        intro q
        rw [Finset.disjoint_left]
        intro v hv ht
        exact (Finset.mem_sdiff.mp (hE hv)).2 (Finset.mem_union_left _ (hRes _ ht))
      hCT := hCT, hCOrd := hCO, hcenter := hcenter, hball := hball
      hunique := dedicated_gate_unique G s e hsep hsInj Ord T hOrdLabel
      hcover := by
        intro u hu v hv huv
        have hvB : v∈vertexBoundary G C := mem_vertexBoundary.mpr
          ⟨fun hc=>Finset.disjoint_left.mp hCO hc hv,u,hu,huv⟩
        obtain ⟨i,hi⟩ := heSurj v hvB
        exact ⟨i,hi ▸ dedicated_gate_exit G s e hsep Ord T i (heOrd i)⟩
      hordinary := fun u hu v hv hadj=>dedicated_ordinary_edge G s e hsep (hOrdLabel u hu) (hOrdLabel v hv) hadj
      htarget := fun q u hu v hv hadj=>dedicated_ordinary_edge G s e hsep (hOrdLabel v hv) (hTlabels q u hu) (G.symm.1 _ _ hadj) }
  rcases clean_connected_physical_port_stems_or_shore G s e center hsep hsInj W Ord T data hconn
    hOrdLabel hTOrd hTlabels
    (fun q r hqr=>RS.disjoint (tgt q) (tgt r) (fun h=>hqr (htgt h)))
    (fun i hi=>Finset.disjoint_left.mp hCO (hcenterProp i).1 hi)
    (fun i q hi=>Finset.disjoint_left.mp (hCT q) (hcenterProp i).1 hi)
    (fun i=>(hcenterProp i).2)
    with ⟨perm,tp,stems,ht,hp,hl,hi,hd,hsum⟩ | hshore
  · exact Or.inr ⟨center,e,perm,tp,stems,heInj,hExit,hExitSurj,ht,hp,hl,hi,hd,hsum⟩
  · exact Or.inl hshore


#print axioms reservoir_connected_port_stems
end VivianPortFlow
