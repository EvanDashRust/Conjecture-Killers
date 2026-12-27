import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Algebra.BigOperators.Ring.Finset
namespace Vivian262
open Finset SimpleGraph
open scoped Classical BigOperators
variable {V : Type*} [DecidableEq V]

noncomputable def dIn (G : SimpleGraph V) (S : Finset V) (v : V) : Nat :=
  (S.filter (fun w=>G.Adj v w)).card

noncomputable def bDef (G : SimpleGraph V) (S : Finset V) : Nat :=
  ∑v∈S,(3-dIn G S v)

theorem dIn_le (G : SimpleGraph V) {S T : Finset V} (h : S⊆T) (v : V) :
    dIn G S v≤dIn G T v := by
  unfold dIn
  exact Finset.card_le_card (fun x hx=>Finset.mem_filter.mpr ⟨h (Finset.mem_filter.mp hx).1,(Finset.mem_filter.mp hx).2⟩)

theorem dIn_partition (G : SimpleGraph V) {S T : Finset V} (h : S⊆T) (v : V) :
    dIn G S v+dIn G (T\S) v=dIn G T v := by
  classical
  unfold dIn
  have he : S.filter (fun w=>G.Adj v w)∪(T\S).filter (fun w=>G.Adj v w)=T.filter (fun w=>G.Adj v w) := by
    ext w
    simp only [Finset.mem_union,Finset.mem_filter,Finset.mem_sdiff]
    by_cases hh : w∈S
    · simp [hh,h hh]
    · simp [hh]
  have hd : Disjoint (S.filter (fun w=>G.Adj v w)) ((T\S).filter (fun w=>G.Adj v w)) := by
    rw [Finset.disjoint_left]
    intro w hw hw'
    exact (Finset.mem_sdiff.mp (Finset.mem_filter.mp hw').1).2 (Finset.mem_filter.mp hw).1
  rw [←Finset.card_union_of_disjoint hd,he]

noncomputable def cross (G : SimpleGraph V) (S T : Finset V) : Nat :=
  ∑v∈S,dIn G T v

theorem cross_comm (G : SimpleGraph V) (S T : Finset V) : cross G S T=cross G T S := by
  classical
  unfold cross dIn
  calc
    _ = ∑a∈S,∑b∈T,if G.Adj a b then 1 else 0 := by
      apply Finset.sum_congr rfl
      intro a ha
      exact Finset.natCast_card_filter (R:=ℕ) _ _
    _ = ∑b∈T,∑a∈S,if G.Adj a b then 1 else 0 := Finset.sum_comm
    _ = ∑b∈T,∑a∈S,if G.Adj b a then 1 else 0 := by
      apply Finset.sum_congr rfl
      intro b hb
      apply Finset.sum_congr rfl
      intro a ha
      simp only [G.adj_comm a b]
    _ = _ := by
      apply Finset.sum_congr rfl
      intro b hb
      exact Finset.sum_boole (R:=ℕ) _ _

noncomputable def paid (G : SimpleGraph V) (W U : Finset V) : Finset V :=
  (W\U).filter (fun v=>2≤dIn G U v)

noncomputable def weakContacts (G : SimpleGraph V) (W U : Finset V) : Finset V :=
  (W\U).filter (fun v=>1≤dIn G U v ∧ dIn G U v≤2)

/-- Unlike an edge cut, each exterior vertex touched 1 or 2 times
costs one truncated-degree unit; each touched three or more times
costs zero. No upper bound on any host degree. -/
theorem optimized_deficit_union (G : SimpleGraph V) (W U : Finset V) (hUW : U⊆W) :
    bDef G (U∪paid G W U)≤(∑u∈U,(3-dIn G W u))+(weakContacts G W U).card := by
  classical
  let P := paid G W U
  let X := U∪P
  let C := W\X
  have hP : P⊆W\U := Finset.filter_subset _ _
  have hPX : P⊆X := Finset.subset_union_right
  have hUX : U⊆X := Finset.subset_union_left
  have hXW : X⊆W := Finset.union_subset hUW (fun _ h=>(Finset.mem_sdiff.mp (hP h)).1)
  have hdis : Disjoint U P := by
    rw [Finset.disjoint_left]
    intro v hv hp
    exact (Finset.mem_sdiff.mp (hP hp)).2 hv
  have hOld : (∑u∈U,(3-dIn G X u))≤(∑u∈U,(3-dIn G W u))+cross G U C := by
    unfold cross
    rw [←Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro u hu
    have h := dIn_partition G hXW u
    change dIn G X u+dIn G C u=dIn G W u at h
    omega
  have hNew : (∑v∈P,(3-dIn G X v))≤∑v∈P,(3-dIn G U v) :=
    Finset.sum_le_sum (fun v _=>by have := dIn_le G hUX v;omega)
  have hC : C=(W\U).filter (fun v=>¬2≤dIn G U v) := by
    ext v
    simp only [C,X,P,paid,Finset.mem_sdiff,Finset.mem_union,Finset.mem_filter]
    tauto
  have hcost : cross G U C+(∑v∈P,(3-dIn G U v))=(weakContacts G W U).card := by
    rw [cross_comm]
    unfold cross
    rw [hC]
    change (∑v∈(W\U).filter (fun v=>¬2≤dIn G U v),dIn G U v)+
      (∑v∈(W\U).filter (fun v=>2≤dIn G U v),(3-dIn G U v))=_
    rw [Finset.sum_filter,Finset.sum_filter,←Finset.sum_add_distrib]
    have he : (∑v∈W\U,((if ¬2≤dIn G U v then dIn G U v else 0)+(if 2≤dIn G U v then 3-dIn G U v else 0)))=
        ∑v∈W\U,if 1≤dIn G U v ∧ dIn G U v≤2 then 1 else 0 := by
      apply Finset.sum_congr rfl
      intro v hv
      split_ifs <;> omega
    rw [he]
    exact Finset.sum_boole (R:=ℕ) _ _
  change bDef G X≤_
  unfold bDef
  change (∑v∈U∪P,(3-dIn G X v))≤_
  rw [Finset.sum_union hdis]
  omega

#print axioms optimized_deficit_union
end Vivian262

namespace Vivian262
open Finset SimpleGraph
open scoped Classical BigOperators
variable {V : Type*} [DecidableEq V]

/-- No two exterior sites can spend the same unordered pair of
old vertices without making a physical four-cycle. -/
theorem no_four_common_pairs (G : SimpleGraph V)
    (hNo : ¬∃v : V,∃p : G.Walk v v,p.IsCycle∧p.length=4)
    (U : Finset V) {a b y z : V} (ha : a∈U) (hb : b∈U)
    (hy : y∉U) (hz : z∉U) (hab : a≠b) (hyz : y≠z)
    (h1 : G.Adj y a) (h2 : G.Adj y b) (h3 : G.Adj z a) (h4 : G.Adj z b) : False := by
  let p : G.Walk y y := .cons h1 (.cons h3.symm (.cons h4 (.cons h2.symm .nil)))
  have hya : y≠a := fun h=>hy (h.symm ▸ ha)
  have hyb : y≠b := fun h=>hy (h.symm ▸ hb)
  have hza : z≠a := fun h=>hz (h.symm ▸ ha)
  have hzb : z≠b := fun h=>hz (h.symm ▸ hb)
  have hc : p.IsCycle := by
    apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
    constructor
    · rw [Walk.isPath_def]
      simp [p,Walk.tail_cons,hza.symm,hya.symm,hab,hzb,hyz.symm,hyb.symm]
    · simp [p]
  exact hNo ⟨y,p,hc,by simp [p]⟩

theorem exterior_pair_budget (G : SimpleGraph V) (W U : Finset V)
    (hNo : ¬∃v : V,∃p : G.Walk v v,p.IsCycle∧p.length=4) :
    (∑v∈W\U,Nat.choose (dIn G U v) 2)≤Nat.choose U.card 2 := by
  classical
  let T := W\U
  let P := fun v:V=>(U.filter (fun w=>G.Adj v w)).powersetCard 2
  have hdis : (T:Set V).PairwiseDisjoint P := by
    intro y hy z hz hyz
    change Disjoint (P y) (P z)
    rw [Finset.disjoint_left]
    intro S hSy hSz
    obtain ⟨hsY,hcard⟩ := Finset.mem_powersetCard.mp hSy
    obtain ⟨hsZ,_⟩ := Finset.mem_powersetCard.mp hSz
    obtain ⟨a,b,hab,hEq⟩ := Finset.card_eq_two.mp hcard
    have ha : a∈S := by rw [hEq];simp
    have hb : b∈S := by rw [hEq];simp
    have haY := Finset.mem_filter.mp (hsY ha)
    have hbY := Finset.mem_filter.mp (hsY hb)
    have haZ := Finset.mem_filter.mp (hsZ ha)
    have hbZ := Finset.mem_filter.mp (hsZ hb)
    exact no_four_common_pairs G hNo U haY.1 hbY.1 (Finset.mem_sdiff.mp hy).2 (Finset.mem_sdiff.mp hz).2 hab hyz haY.2 hbY.2 haZ.2 hbZ.2
  have hsub : T.biUnion P⊆U.powersetCard 2 := by
    intro S hS
    obtain ⟨v,hv,hSv⟩ := Finset.mem_biUnion.mp hS
    obtain ⟨hSsub,hcard⟩ := Finset.mem_powersetCard.mp hSv
    exact Finset.mem_powersetCard.mpr ⟨hSsub.trans (Finset.filter_subset _ _),hcard⟩
  have h := Finset.card_le_card hsub
  rw [Finset.card_biUnion hdis,Finset.card_powersetCard] at h
  change (∑v∈T,Nat.choose (dIn G U v) 2)≤_
  convert h using 1
  apply Finset.sum_congr rfl
  intro v hv
  unfold P dIn
  exact (Finset.card_powersetCard 2 _).symm

#print axioms exterior_pair_budget
end Vivian262

namespace Vivian262
open Finset SimpleGraph
open scoped Classical BigOperators
variable {V : Type*} [DecidableEq V]

theorem paid_charge_point (k : Nat) :
    3*(if 2≤k then 1 else 0) ≤ Nat.choose k 2+2*(if 1≤k∧k≤2 then 1 else 0) := by
  by_cases h : 3≤k
  · have hc := Nat.choose_le_choose 2 h
    change 3≤Nat.choose k 2 at hc
    simp [show 2≤k by omega,show ¬(1≤k∧k≤2) by omega,hc]
  · have hh : k=0∨k=1∨k=2 := by omega
    rcases hh with rfl|rfl|rfl <;> decide

/-- Pair budget weighted by the contact charge: a paid vertex uses at
least three pairs unless it incurs a weak contact unit. -/
theorem paid_weighted_size_bound (G : SimpleGraph V) (W U : Finset V)
    (hNo : ¬∃v : V,∃p : G.Walk v v,p.IsCycle∧p.length=4) :
    3*(paid G W U).card≤Nat.choose U.card 2+2*(weakContacts G W U).card := by
  classical
  let T := W\U
  have h := exterior_pair_budget G W U hNo
  have hp : (paid G W U).card=(∑v∈T,if 2≤dIn G U v then 1 else 0) := by
    unfold paid
    exact (Finset.sum_boole (R:=ℕ) _ _).symm
  have hw : (weakContacts G W U).card=(∑v∈T,if 1≤dIn G U v∧dIn G U v≤2 then 1 else 0) := by
    unfold weakContacts
    exact (Finset.sum_boole (R:=ℕ) _ _).symm
  rw [hp,hw,Finset.mul_sum,Finset.mul_sum]
  calc
    _ ≤ ∑v∈T,(Nat.choose (dIn G U v) 2+2*(if 1≤dIn G U v∧dIn G U v≤2 then 1 else 0)) :=
      Finset.sum_le_sum (fun v _=>paid_charge_point (dIn G U v))
    _ = (∑v∈T,Nat.choose (dIn G U v) 2)+∑v∈T,2*(if 1≤dIn G U v∧dIn G U v≤2 then 1 else 0) := Finset.sum_add_distrib
    _ ≤ _ := Nat.add_le_add_right h _

theorem small_weak_contact_pocket (G : SimpleGraph V) (W U : Finset V)
    (hUW : U⊆W) (hFull : ∀v∈U,3≤dIn G W v)
    (hNo : ¬∃v : V,∃p : G.Walk v v,p.IsCycle∧p.length=4)
    (hweak : (weakContacts G W U).card≤1) :
    bDef G (U∪paid G W U)≤1 ∧
    (U∪paid G W U).card≤U.card+(Nat.choose U.card 2+2)/3 := by
  have h := optimized_deficit_union G W U hUW
  have hz : (∑u∈U,(3-dIn G W u))=0 := by
    apply Finset.sum_eq_zero
    intro v hv
    have := hFull v hv
    omega
  rw [hz,zero_add] at h
  have hs := paid_weighted_size_bound G W U hNo
  have hu := Finset.card_union_le U (paid G W U)
  exact ⟨h.trans hweak,by omega⟩

#print axioms paid_weighted_size_bound
#print axioms small_weak_contact_pocket
end Vivian262
