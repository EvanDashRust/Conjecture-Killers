import VivianFillBank
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian Filter
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Bring three disjoint 100D-flip routes to any prescribed interior
scale, while reserving the two designated terminal reservoirs. -/
theorem scale_three_routes {G : SimpleGraph V} {W : Finset V}
    {RS : ReservoirSystem G W} (P : Fin 3→ProtectedFamily RS)
    (hW : MinimalCore G W) (hOk : ParamsOk W.card)
    (hSize : ∀r,(P r).span=100*D W.card∧(P r).base≤100*D W.card*(9*D W.card+3)∧
      (P r).thin.card≤600*(D W.card)^2)
    (hPt : ∀r r',r≠r'→Disjoint (P r).thin (P r').thin)
    (hPr : ∀r r',r≠r'→Disjoint (P r).used (P r').used)
    (hReserve : ∀r i,i∈(P r).used→i.val<4*(L W.card)^20)
    (hC : 2*(H W.card+1)+2≤D W.card) (hH : 4*H W.card+2≤2*D W.card)
    (target : Nat) (hlo : (D W.card)^3-30*D W.card≤target) (hhi : target≤2*(D W.card)^3) :
    ∃ R : Fin 3→ProtectedFamily RS,
      (∀i,(R i).span=100*D W.card∧target≤(R i).base∧
        (R i).base≤target+2*D W.card∧(R i).thin.card≤600*(D W.card)^2+2*(D W.card)^4)∧
      (∀i j,i≠j→Disjoint (R i).thin (R j).thin)∧
      (∀i j,i≠j→Disjoint (R i).used (R j).used)∧
      (∀i k,k∈(R i).used→k.val<4*(L W.card)^20∨
        (5*(L W.card)^20+2≤k.val∧k.val<5*(L W.card)^20+2+6*(D W.card)^3)) := by
  classical
  let d := D W.card
  let m := 2*d^3
  let t := 5*(L W.card)^20+2
  let c := 2*(H W.card+1)+2
  have hd : 10000≤d := by
    unfold d D
    calc 10000≤100^5 := by decide
      _≤(L W.card)^5 := Nat.pow_le_pow_left hOk.L_ge _
  have hc : c≤d := hC
  have hbase : 100*d*(9*d+3)≤d^3-30*d := by
    have h1 : 330*d≤100*d^2 := by
      calc 330*d≤(100*d)*d := Nat.mul_le_mul_right d (by omega)
        _=100*d^2 := by ring
    have h2 : 1000*d^2≤d^3 := by
      calc 1000*d^2≤d*d^2 := Nat.mul_le_mul_right _ (by omega)
        _=d^3 := by ring
    have he : 100*d*(9*d+3)+30*d=900*d^2+330*d := by ring
    omega
  let X := Finset.univ.biUnion (fun r : Fin 3=>(P r).thin)
  have hX : X.card≤1800*d^2 := by
    calc X.card≤∑i,(P i).thin.card := Finset.card_biUnion_le
      _≤∑_i : Fin 3,600*d^2 := Finset.sum_le_sum (fun i _=>(hSize i).2.2)
      _=1800*d^2 := by simp;ring
  have hPX : ∀i,(P i).thin⊆X := fun i=>
    Finset.subset_biUnion_of_mem (fun r : Fin 3=>(P r).thin) (Finset.mem_univ i)
  have htRes : t+3*m<tRes W.card := by
    unfold t m d
    have h := hOk.res_count_ok
    have h1 : 3*(2*(D W.card)^3)≤20*(D W.card)^3 := by omega
    omega
  let f : Fin 3→Fin m→Fin (tRes W.card) := fun r k=>⟨t+r.val*m+k.val,by
    have h1 := Nat.mul_le_mul_right m (show r.val+1≤3 by have := r.isLt;omega)
    rw [Nat.add_mul] at h1
    have h2 := k.isLt
    omega⟩
  have hf : ∀i,Function.Injective (f i) := by
    intro i a b h
    have he := congrArg Fin.val h
    change t+i.val*m+a.val=t+i.val*m+b.val at he
    exact Fin.ext (by omega)
  have hfBoth : ∀i j a b,f i a=f j b→i=j∧a=b := by
    intro i j a b h
    have he := congrArg Fin.val h
    change t+i.val*m+a.val=t+j.val*m+b.val at he
    have ha := a.isLt
    have hb := b.isLt
    have hij : i.val=j.val := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with h|h
      · have h1 := Nat.mul_le_mul_right m (show i.val+1≤j.val by omega)
        rw [Nat.add_mul] at h1
        omega
      · have h1 := Nat.mul_le_mul_right m (show j.val + 1 ≤ i.val by omega)
        rw [Nat.add_mul] at h1
        omega
    exact ⟨Fin.ext hij,Fin.ext (by rw [hij] at he;omega)⟩
  have hfRange : ∀i k,t≤(f i k).val∧(f i k).val<t+3*m := by
    intro i k
    change t≤t+i.val*m+k.val∧t+i.val*m+k.val<t+3*m
    have hi := Nat.mul_le_mul_right m (show i.val+1≤3 by have := i.isLt;omega)
    rw [Nat.add_mul] at hi
    have hk := k.isLt
    omega
  have hfresh : ∀i j k,f i k∉(P j).used := by
    intro i j k h
    have h1 := (hfRange i k).1
    have h2 := hReserve j (f i k) h
    unfold t at h1
    omega
  have hBudget : X.card+3*(m*c)≤(L W.card)^40 := by
    have h1 : m*c≤m*d := Nat.mul_le_mul_left m hc
    have h2 : d^2≤d^4 := Nat.pow_le_pow_right (by omega) (by decide)
    have h3 : 1806≤d^4 := by
      calc 1806≤10000^4 := by decide
        _ ≤ d^4 := Nat.pow_le_pow_left hd _
    calc X.card+3*(m*c)≤1800*d^2+3*(m*d) := Nat.add_le_add hX (Nat.mul_le_mul_left _ h1)
      _≤1800*d^4+3*(m*d) := Nat.add_le_add_right (Nat.mul_le_mul_left _ h2) _
      _=1806*d^4 := by unfold m;ring
      _≤d^4*d^4 := Nat.mul_le_mul_right _ h3
      _=(L W.card)^40 := by unfold d D;ring
  have hreach : ∀i,target≤(P i).base+m := by intro i;change target≤2*d^3 at hhi;unfold m;omega
  have hstart : ∀i,(P i).base≤target+4*H W.card+2 := by
    intro i
    have h := (hSize i).2.1
    change _≤100*d*(9*d+3) at h
    change d^3-30*d≤target at hlo
    omega
  obtain ⟨R,Y,hR,hY⟩ := fill_bank hW hOk 3 m target P f hPX hf
    (fun i k=>hfresh i i k) hBudget hreach hstart
  have hRu : ∀i,(R i).used⊆(P i).used∪Finset.univ.image (f i) := fun i=>(hR i).2.2.2.1
  have hRt : ∀i,(R i).thin=(P i).thin∪Y i := fun i=>(hR i).2.2.2.2.1
  have hYsize : ∀i,(Y i).card≤m*c := fun i=>(hR i).2.2.2.2.2.1
  have hYX : ∀i,Disjoint (Y i) X := fun i=>(hR i).2.2.2.2.2.2.1
  refine ⟨R,?_,?_,?_,?_⟩
  · intro i
    obtain ⟨_,_,_,_,_,_,_,_,hl,hh,hs⟩ := hR i
    refine ⟨hs.trans (hSize i).1,hl,by omega,?_⟩
    rw [hRt]
    have h1 := Finset.card_union_le (P i).thin (Y i)
    have h2 := (hSize i).2.2
    have h3 := (hYsize i).trans (Nat.mul_le_mul_left m hc)
    have he : m*d=2*d^4 := by unfold m;ring
    rw [he] at h3
    change _≤600*d^2 at h2
    change _≤600*d^2+2*d^4
    omega
  · intro i j h
    rw [hRt,hRt]
    exact Finset.disjoint_union_left.mpr ⟨Finset.disjoint_union_right.mpr ⟨hPt i j h,
        (Disjoint.mono_right (hPX i) (hYX j)).symm⟩,
      Finset.disjoint_union_right.mpr ⟨Disjoint.mono_right (hPX j) (hYX i),hY i j h⟩⟩
  · intro i j h
    rw [Finset.disjoint_left]
    intro k hk hk'
    rcases Finset.mem_union.mp (hRu i hk) with h1|h1 <;> rcases Finset.mem_union.mp (hRu j hk') with h2|h2
    · exact Finset.disjoint_left.mp (hPr i j h) h1 h2
    · obtain ⟨v,_,rfl⟩ := Finset.mem_image.mp h2
      exact hfresh j i v h1
    · obtain ⟨v,_,rfl⟩ := Finset.mem_image.mp h1
      exact hfresh i j v h2
    · obtain ⟨a,_,ha⟩ := Finset.mem_image.mp h1
      obtain ⟨b,_,hb⟩ := Finset.mem_image.mp h2
      exact h (hfBoth i j a b (ha.trans hb.symm)).1
  · intro i k hk
    rcases Finset.mem_union.mp (hRu i hk) with h|h
    · exact Or.inl (hReserve i k h)
    · obtain ⟨a,_,rfl⟩ := Finset.mem_image.mp h
      have h := hfRange i a
      exact Or.inr (by simpa [t,m,d,←Nat.mul_assoc] using h)

#print axioms scale_three_routes
end VivianPortFlow
