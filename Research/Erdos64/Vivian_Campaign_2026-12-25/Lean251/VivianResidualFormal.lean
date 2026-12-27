import TheoremC.ResidualFlow

/-! The multi-source residual bound for the actual split-node flow network.
   Uses Fangtang's published TheoremC.ResidualFlow at commit
   96e26f1f10ba1de172888af933c39a299ab52c5a (CC BY 4.0 manuscript).
   New observation: a gate-free zero-cost reversal cannot begin at a blocked
   first ordinary vertex, so the existing reversal-exception theorem suffices. -/

open SimpleGraph
open scoped Classical
namespace Erdos64Vivian
open TheoremC

variable {V : Type*} [DecidableEq V]
variable {G : SimpleGraph V} {Ord : Finset V} {S T : Fin 5 → Finset V}

/-- A blocked source exit used by a flow is its first ordinary vertex.
A zero-cost backward walk from it would need to cross its source gate;
a gate-free such walk is impossible. -/
theorem blocked_first_no_ordinary_reverse
    (F : Flow01 G Ord S T) {i : Fin 5} {w v : V}
    (hfirst : (FNode.gateS i, FNode.vin w) ∈ F.arcs)
    (p : F.ResWalk (.vin w) (.vout v)) (hc : p.cost = 0)
    (ho : ∀ z ∈ p.verts, z.isOrd) : False := by
  cases p with
  | @cons x y z harc rest =>
    have hzero : F.resCost (.vin w) y = 0 := by
      simp only [Flow01.ResWalk.cost] at hc
      omega
    have hback : (y, FNode.vin w) ∈ F.arcs := by
      rcases harc with hforward | hback
      · have hcost := F.resCost_fwd hforward.1
        omega
      · exact hback
    have hy : y = FNode.gateS i := Flow01.in_arc_unique hback hfirst
    have hyord := ho y (by
      simp only [Flow01.ResWalk.verts, List.mem_cons]
      exact Or.inr (Flow01.ResWalk.start_mem_verts rest))
    rw [hy] at hyord
    exact hyord

/-- Reachability from the SET of unused source gates, rather than a
preselected one. The artificial supersource's first unit cost can be
added separately; here the walk begins at that gate. -/
noncomputable def multiReach (F : Flow01 G Ord S T) (c : Nat) : Finset V :=
  Ord.filter (fun v => ∃ i : Fin 5, ¬ F.usedS i ∧
    ∃ p : F.ResWalk (.gateS i) (.vout v), p.cost ≤ c)

/-- Select a source-gate path of cost ≤c to an in-node. -/
def inReach (F : Flow01 G Ord S T) (c : Nat) (v : V) : Prop :=
  ∃ i : Fin 5, ¬ F.usedS i ∧
    ∃ p : F.ResWalk (.gateS i) (.vin v), p.cost ≤ c

/-- The actual residual-growth cardinal bound, assuming that every
inaccessible boundary neighbor is a used first exit. This assumption is
proved by the next theorem for the one-exit-per-gate network. -/
theorem multi_source_growth_of_first
    (F : Flow01 G Ord S T) (hcf : F.IsCycleFree)
    (U : Finset V) (hOrd : U ⊆ Ord) (c : Nat)
    (hfirst : ∀ v ∈ U, ¬ inReach F (c+1) v →
      ∃ i : Fin 5, (FNode.gateS i, FNode.vin v) ∈ F.arcs) :
    U.card ≤ (U ∩ multiReach F (c+2)).card + F.val := by
  classical
  have hbad_sub : U \ multiReach F (c+2) ⊆
      U.filter (fun v => F.usedOrd v ∧
        ¬ ∃ w ∈ U, ∃ p : F.ResWalk (.vin w) (.vout v),
          p.cost = 0 ∧ ∀ z ∈ p.verts, z.isOrd) := by
    intro v hv
    rcases Finset.mem_sdiff.mp hv with ⟨hvU,hvnF⟩
    have hvOrd := hOrd hvU
    refine Finset.mem_filter.mpr ⟨hvU, ?_, ?_⟩
    · by_contra hnUsed
      have hvin : inReach F (c+1) v := by
        by_contra hn
        obtain ⟨i,hi⟩ := hfirst v hvU hn
        exact hnUsed ((F.in_vin_iff_usedOrd).mp ⟨.gateS i,hi⟩)
      obtain ⟨i,hi,pv,hpv⟩ := hvin
      have hb : BaseArc G Ord S T (.vin v) (.vout v) := ⟨rfl,hvOrd⟩
      have hres : F.ResArc (.vin v) (.vout v) :=
        Or.inl ⟨hb,fun v' h1 h2 => by cases h1; exact hnUsed⟩
      let pfull : F.ResWalk (.gateS i) (.vout v) := pv.append (.cons hres (.nil _))
      have hcost : pfull.cost ≤ c+2 := by
        change (pv.append (.cons hres (.nil _))).cost ≤ c+2
        rw [Flow01.ResWalk.cost_append]
        simp [Flow01.ResWalk.cost, F.resCost_fwd hb]
        omega
      exact hvnF (Finset.mem_filter.mpr ⟨hvOrd,i,hi,pfull,hcost⟩)
    · rintro ⟨w,hw,p,hpc,hpo⟩
      have hwIn : inReach F (c+1) w := by
        by_contra hn
        obtain ⟨i,hi⟩ := hfirst w hw hn
        exact blocked_first_no_ordinary_reverse F hi p hpc hpo
      obtain ⟨i,hi,pw,hpw⟩ := hwIn
      have hcost : (pw.append p).cost ≤ c+2 := by
        rw [Flow01.ResWalk.cost_append,hpc]
        omega
      exact hvnF (Finset.mem_filter.mpr ⟨hvOrd,i,hi,pw.append p,hcost⟩)
  have hbad := le_trans (Finset.card_le_card hbad_sub) (F.reversal_exceptions hcf U).1
  have hsplit := Finset.card_sdiff_add_card_inter U (multiReach F (c+2))
  omega

/-- Every boundary neighbor is adjacent to some already-reachable ordinary
vertex, or is an exit of a source gate. If each source gate has at most one
ordinary exit, any inaccessible neighbor must be its used first exit.
No selection of the unused source gate is assumed in advance. -/
theorem multi_source_growth_step
    (F : Flow01 G Ord S T) (hcf : F.IsCycleFree) (U : Finset V)
    (hOrd : U ⊆ Ord) (c : Nat)
    (huniqueExit : ∀ (i : Fin 5) (v w : V),
      BaseArc G Ord S T (.gateS i) (.vin v) →
      BaseArc G Ord S T (.gateS i) (.vin w) → v = w)
    (hcontact : ∀ w ∈ U,
      (∃ u ∈ multiReach F c, G.Adj u w) ∨
        ∃ i : Fin 5, BaseArc G Ord S T (.gateS i) (.vin w)) :
    U.card ≤ (U ∩ multiReach F (c+2)).card + F.val := by
  classical
  apply multi_source_growth_of_first F hcf U hOrd c
  intro w hw hn
  rcases hcontact w hw with ⟨u,hu,huw⟩ | ⟨i,hb⟩
  · rcases Finset.mem_filter.mp hu with ⟨huOrd,i,hi,pu,hpu⟩
    have hb : BaseArc G Ord S T (.vout u) (.vin w) := ⟨huOrd,hOrd hw,huw⟩
    have hres : F.ResArc (.vout u) (.vin w) :=
      Or.inl ⟨hb,fun _ h => by cases h⟩
    have hcost : (pu.append (.cons hres (.nil _))).cost ≤ c+1 := by
      rw [Flow01.ResWalk.cost_append]
      simp [Flow01.ResWalk.cost,F.resCost_fwd hb]
      omega
    exact (hn ⟨i,hi,pu.append (.cons hres (.nil _)),hcost⟩).elim
  · by_cases hi : F.usedS i
    · obtain ⟨y,hy⟩ := hi
      have hb' := F.sub_base _ hy
      cases y with
      | vin v =>
        have hvw : v=w := huniqueExit i v w hb' hb
        subst v
        exact ⟨i,hy⟩
      | gateS j => simp [BaseArc] at hb'
      | gateT j => simp [BaseArc] at hb'
      | vout v => simp [BaseArc] at hb'
    · have hres : F.ResArc (.gateS i) (.vin w) :=
        Or.inl ⟨hb,fun _ h => by cases h⟩
      have hc : (Flow01.ResWalk.cons hres (.nil _)).cost ≤ c+1 := by
        simp [Flow01.ResWalk.cost,F.resCost_fwd hb]
      exact (hn ⟨i,hi,.cons hres (.nil _),hc⟩).elim

#print axioms blocked_first_no_ordinary_reverse
#print axioms multi_source_growth_of_first
#print axioms multi_source_growth_step
end Erdos64Vivian
