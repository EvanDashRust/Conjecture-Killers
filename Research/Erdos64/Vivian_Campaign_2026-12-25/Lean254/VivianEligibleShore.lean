import VivianPortPhysical
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 2000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- All physical small cyclic shores, not merely a selected disjoint family. -/
def SmallShore (G : SimpleGraph V) (W C : Finset V) : Prop :=
  C⊆W ∧ C.card≤5354 ∧ (orientedCut G C).card≤4 ∧
  (∃b,RootedConnected G C b) ∧
  ∃ (v : ↥(↑C : Set V)) (p : (G.induce (↑C : Set V)).Walk v v),p.IsCycle

def EligibleShore (G : SimpleGraph V) (W C : Finset V) : Prop :=
  SmallShore G W C ∧
  ∀ D,SmallShore G W D→(orientedCut G D).card<(orientedCut G C).card→Disjoint C D

theorem rooted_connected_short_walk (G : SimpleGraph V) {C : Finset V} {b : V}
    (h : RootedConnected G C b) {v : V} (hv : v∈C) :
    ∃p : G.Walk b v,p.length<C.card ∧ ∀w∈p.support,w∈C := by
  obtain ⟨p,hp⟩ := h.2 v hv
  let q : G.Walk b v := p.toPath
  have hq : q.IsPath := p.toPath.property
  have hsub : ∀w∈q.support,w∈C := fun w hw=>hp w (p.support_toPath_subset_support hw)
  have hcard : q.support.toFinset.card≤C.card := by
    apply Finset.card_le_card
    intro w hw
    exact hsub w (List.mem_toFinset.mp hw)
  rw [List.toFinset_card_of_nodup hq.support_nodup,SimpleGraph.Walk.length_support] at hcard
  exact ⟨q,by omega,hsub⟩

theorem rooted_connected_rebase (G : SimpleGraph V) {C : Finset V} {a b : V}
    (h : RootedConnected G C a) (hb : b∈C) : RootedConnected G C b := by
  refine ⟨hb,?_⟩
  intro v hv
  obtain ⟨p,hp⟩ := h.2 b hb
  obtain ⟨q,hq⟩ := h.2 v hv
  refine ⟨p.reverse.append q,?_⟩
  intro w hw
  rcases walk_support_append_mem _ _ hw with hp'|hq'
  · rw [SimpleGraph.Walk.support_reverse,List.mem_reverse] at hp'
    exact hp w hp'
  · exact hq w hq'

/-- Every covered vertex is within a bounded walk of an eligible shore,
by descending strictly through crossing shores of smaller cut. The
factor of four only bounds the number of possible cut decrements. -/
theorem covered_near_eligible (G : SimpleGraph V) (W C : Finset V)
    (hC : SmallShore G W C) (b : V) (hb : b∈C) :
    ∃ D, EligibleShore G W D ∧ ∃ w∈D,∃p : G.Walk b w,
      p.length≤(orientedCut G C).card*5354 := by
  classical
  have hrec : ∀ n,∀ C : Finset V, (orientedCut G C).card=n →
      SmallShore G W C → ∀ b∈C,
      ∃ D,EligibleShore G W D ∧ ∃w∈D,∃p : G.Walk b w,p.length≤n*5354 := by
    intro n
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      intro C hcut hC b hb
      by_cases he : EligibleShore G W C
      · exact ⟨C,he,b,hb,.nil,by simp⟩
      · have hex : ∃D,SmallShore G W D ∧ (orientedCut G D).card<n ∧ ¬Disjoint C D := by
          by_contra hn
          apply he
          refine ⟨hC,?_⟩
          intro D hd hlt
          by_contra hdis
          exact hn ⟨D,hd,by omega,hdis⟩
        obtain ⟨D,hd,hlt,hnd⟩ := hex
        obtain ⟨w,hwC,hwD⟩ := Finset.not_disjoint_iff.mp hnd
        obtain ⟨a,ha⟩ := hC.2.2.2.1
        obtain ⟨p,hp,_⟩ := rooted_connected_short_walk G (rooted_connected_rebase G ha hb) hwC
        obtain ⟨E,hE,v,hv,q,hq⟩ := ih _ hlt D rfl hd w hwD
        refine ⟨E,hE,v,hv,p.append q,?_⟩
        rw [SimpleGraph.Walk.length_append]
        have hmul : ((orientedCut G D).card+1)*5354≤n*5354 :=
          Nat.mul_le_mul_right _ (by omega)
        rw [Nat.add_mul] at hmul
        have hs := hC.2.1
        omega
  exact hrec _ C rfl hC b hb

noncomputable def eligibleCovered (G : SimpleGraph V) (W : Finset V) : Finset V :=
  W.filter (fun b=>∃ C,EligibleShore G W C ∧ b∈C)

/-- A walk of bounded length from b to a seed implies b lies in its halo. -/
theorem walk_to_halo (G : SimpleGraph V) (U : Finset V) {u v : V}
    (p : G.Walk u v) (hv : v∈U) : u∈badHalo G U p.length := by
  induction p with
  | nil => exact hv
  | cons h _ ih =>
    exact halo_adj G (ih hv) h

theorem covered_subset_eligible_halo (G : SimpleGraph V) (W : Finset V)
    (r : Nat) (hr : 4*5354≤r) :
    shoreCoveredConnected G W⊆badHalo G (eligibleCovered G W) r := by
  classical
  intro b hb
  obtain ⟨_,C,hbC,hCW,hroot,hmax,hcut,hcyc⟩ := Finset.mem_filter.mp hb
  have hs : SmallShore G W C := ⟨hCW,hmax,hcut,⟨b,hroot⟩,hcyc⟩
  obtain ⟨D,hD,w,hw,p,hp⟩ := covered_near_eligible G W C hs b hroot.1
  have hwE : w∈eligibleCovered G W := Finset.mem_filter.mpr ⟨hD.1.1 hw,D,hD,hw⟩
  exact halo_monotone G _ (hp.trans (le_trans (Nat.mul_le_mul_right _ hcut) hr)) (walk_to_halo G _ p hwE)

theorem covered_card_le_eligible_factor (G : SimpleGraph V) (W : Finset V)
    (hcubic : ∀v,G.degree v=3) (r : Nat) (hr : 4*5354≤r) :
    (shoreCoveredConnected G W).card≤4^r*(eligibleCovered G W).card :=
  (Finset.card_le_card (covered_subset_eligible_halo G W r hr)).trans
    (badHalo_card G _ (fun v=>le_of_eq (hcubic v)) r)

/-- For eligible module in a clean region, all port linkages succeed;
a smaller cyclic connected shore through it is explicitly forbidden. -/
theorem eligible_reservoir_all_ports
    (G : SimpleGraph V) {W X R C : Finset V} (b : V) (radius : Nat)
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (RS : ReservoirSystem G W)
    (hX : (X.card:ℝ)≤(L W.card:ℝ)^40)
    (hP : ((RS.allVerts∪X).card:ℝ)≤(L W.card:ℝ)^150)
    (hR : R⊆pruneE G W (RS.allVerts∪X))
    (hExp : ∀ A⊆R,s₀≤A.card→A.card≤M W.card→K<(extN G R A).card)
    (he : EligibleShore G W C)
    (hCsize : 3≤C.card) (hb : b∈C)
    (hBackBudget : (L W.card:ℝ)^40+5358<ν W.card*(B W.card:ℝ)/4)
    {portCount : Nat} [NeZero portCount]
    (hcut : (orientedCut G C).card=portCount)
    (tgt : Fin portCount→Fin (tRes W.card)) (htgt : Function.Injective tgt)
    (spare : Fin (tRes W.card)) (hspare : ∀i,spare≠tgt i)
    (hcenter : ∀v∈C,∃p : G.Walk b v,p.length≤radius)
    (hball : ∀v,(∃p : G.Walk b v,p.length≤s₀+radius+1)→v∈R∧G.degree v=3) :
    ∃ (center e : Fin portCount→V) (perm : Equiv.Perm (Fin portCount)) (tp : Fin portCount→V)
      (stems : ∀i : Fin portCount,G.Walk (center i) (tp i)),
      Function.Injective (fun i=>(center i,e i)) ∧
      (∀i,(center i,e i)∈orientedCut G C) ∧
      (∀v∈orientedCut G C,∃i,(center i,e i)=v) ∧
      (∀i,tp i∈(RS.res (tgt (perm i))).verts) ∧
      (∀i,(stems i).IsPath) ∧
      (∀i,2≤(stems i).length) ∧
      (∀i z,z∈(stems i).support→z≠center i→z≠tp i→z∈W \ (X∪RS.allVerts∪C)) ∧
      (∀i j,i≠j→∀z,z∈(stems i).support→z∈(stems j).support→z=center i∧z=center j) ∧
      (∑i : Fin portCount,(stems i).length)≤portCount*augmentationBudget W.card := by
  obtain ⟨a,ha⟩ := he.1.2.2.2.1
  have hroot := rooted_connected_rebase G ha hb
  have hm : portCount≤5 := by have h:=he.1.2.2.1;omega
  rcases reservoir_connected_port_stems G hW hOk RS hX hP hR hExp tgt htgt spare hspare
    C b radius hm hCsize he.1.2.1 hBackBudget hroot hcut hcenter hball with hshore|hpaths
  · obtain ⟨D,hCD,hDR,hDroot,hDsize,hDcut,hDcyc⟩ := hshore
    have hRW := hR.trans (pruneE_subset_W G W _ hW hOk hP)
    have hs : SmallShore G W D := ⟨hDR.trans hRW,hDsize,by omega,⟨b,hDroot⟩,hDcyc⟩
    have hdis := he.2 D hs (by omega)
    exact (Finset.disjoint_left.mp hdis hb (hCD hb)).elim
  · exact hpaths

#print axioms rooted_connected_short_walk
#print axioms covered_card_le_eligible_factor
#print axioms eligible_reservoir_all_ports
end VivianPortFlow
