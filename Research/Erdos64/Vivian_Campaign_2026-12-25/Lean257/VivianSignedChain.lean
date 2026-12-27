import VivianJoinBank
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*}

/-- Fixed physical connector is a signed switch of zero change. -/
theorem fixed_path_switch (G : SimpleGraph V) {u v : V} (A : Set V)
    (p : G.Walk u v) (hp : p.IsPath) (hA : ∀w∈p.support,w∈A) :
    SignedSwitch G u v A p.length 0 :=
  ⟨p,p,hp,hp,rfl,by simp,hA,hA⟩

/-- Generic serial signed chain. Adjacent regions meet only at the
authorized common endpoint; nonadjacent regions are disjoint.
All sums are realized by actual simple paths. -/
theorem signed_chain (G : SimpleGraph V) (n : Nat)
    (v : Fin (n+1)→V) (A : Fin n→Set V) (a : Fin n→Nat) (d : Fin n→Int)
    (hS : ∀i,SignedSwitch G (v i.castSucc) (v i.succ) (A i) (a i) (d i))
    (hD : ∀i j : Fin n,i.val<j.val→∀w∈A i,w∈A j→i.val+1=j.val∧w=v j.castSucc)
    (hN : 0<n) :
    SignedSwitch G (v 0) (v (Fin.last n)) (⋃i,A i) (∑i,a i) (∑i,d i) := by
  classical
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hn : n=0
    · subst n
      have h := hS 0
      have hU : (⋃i,A i)=A 0 := by
        ext w
        constructor
        · intro hw
          obtain ⟨i,hi⟩ := Set.mem_iUnion.mp hw
          have e : i=0 := Fin.ext (by have := i.isLt; simp at *)
          exact e ▸ hi
        · intro hw
          exact Set.mem_iUnion.mpr ⟨0,hw⟩
      rw [hU]
      simpa [Fin.sum_univ_one] using h
    · let v' : Fin (n+1)→V := v∘Fin.castSucc
      let A' : Fin n→Set V := A∘Fin.castSucc
      let a' : Fin n→Nat := a∘Fin.castSucc
      let d' : Fin n→Int := d∘Fin.castSucc
      have hS' : ∀i,SignedSwitch G (v' i.castSucc) (v' i.succ) (A' i) (a' i) (d' i) := by
        intro i
        exact hS i.castSucc
      have hD' : ∀i j : Fin n,i.val<j.val→∀w∈A' i,w∈A' j→
          i.val+1=j.val∧w=v' j.castSucc := by
        intro i j hij w hw hw'
        exact hD i.castSucc j.castSucc hij w hw hw'
      have hpre := ih v' A' a' d' hS' hD' (by omega)
      let k := Fin.last n
      have hdis : ∀w∈(⋃i,A' i),w∈A k→w=v k.castSucc := by
        intro w hw hw'
        obtain ⟨i,hi⟩ := Set.mem_iUnion.mp hw
        exact (hD i.castSucc k (by simp [k]) w hi hw').2
      have hj : v' (Fin.last n)=v k.castSucc := rfl
      rw [hj] at hpre
      have hjoint := append_signed_switches G (v' 0) (v k.castSucc) (v k.succ)
        (⋃i,A' i) (A k) (∑i,a' i) (a k) (∑i,d' i) (d k) hpre (hS k) hdis
      have hU : (⋃i,A' i)∪A k=⋃i,A i := by
        ext w
        simp only [Set.mem_union,Set.mem_iUnion]
        constructor
        · rintro (⟨i,hi⟩|hk)
          · exact ⟨i.castSucc,hi⟩
          · exact ⟨k,hk⟩
        · rintro ⟨i,hi⟩
          induction i using Fin.lastCases with
          | last => exact Or.inr hi
          | cast i => exact Or.inl ⟨i,hi⟩
      rw [hU] at hjoint
      rw [Fin.sum_univ_castSucc,Fin.sum_univ_castSucc]
      exact hjoint

theorem adjustable_chain (G : SimpleGraph V) (n : Nat)
    (v : Fin (n+1)→V) (A : Fin n→Set V) (a : Fin n→Nat) (d : Fin n→Nat)
    (hS : ∀i,AdjustableFamily G (v i.castSucc) (v i.succ) (A i) (a i) (d i))
    (hD : ∀i j : Fin n,i.val<j.val→∀w∈A i,w∈A j→i.val+1=j.val∧w=v j.castSucc)
    (hN : 0<n) :
    AdjustableFamily G (v 0) (v (Fin.last n)) (⋃i,A i) (∑i,a i) (∑i,d i) := by
  classical
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hn : n=0
    · subst n
      have h := hS 0
      have hU : (⋃i,A i)=A 0 := by
        ext w
        constructor
        · intro hw
          obtain ⟨i,hi⟩ := Set.mem_iUnion.mp hw
          have e : i=0 := Fin.ext (by have := i.isLt; simp at *)
          exact e ▸ hi
        · intro hw
          exact Set.mem_iUnion.mpr ⟨0,hw⟩
      rw [hU]
      simpa [Fin.sum_univ_one] using h
    · let v' : Fin (n+1)→V := v∘Fin.castSucc
      let A' : Fin n→Set V := A∘Fin.castSucc
      let a' : Fin n→Nat := a∘Fin.castSucc
      let d' : Fin n→Nat := d∘Fin.castSucc
      have hS' : ∀i,AdjustableFamily G (v' i.castSucc) (v' i.succ) (A' i) (a' i) (d' i) := by
        intro i
        exact hS i.castSucc
      have hD' : ∀i j : Fin n,i.val<j.val→∀w∈A' i,w∈A' j→
          i.val+1=j.val∧w=v' j.castSucc := by
        intro i j hij w hw hw'
        exact hD i.castSucc j.castSucc hij w hw hw'
      have hpre := ih v' A' a' d' hS' hD' (by omega)
      let k := Fin.last n
      have hdis : ∀w∈(⋃i,A' i),w∈A k→w=v k.castSucc := by
        intro w hw hw'
        obtain ⟨i,hi⟩ := Set.mem_iUnion.mp hw
        exact (hD i.castSucc k (by simp [k]) w hi hw').2
      have hj : v' (Fin.last n)=v k.castSucc := rfl
      rw [hj] at hpre
      have hjoint := append_adjustable_families G (v' 0) (v k.castSucc) (v k.succ)
        (⋃i,A' i) (A k) (∑i,a' i) (a k) (∑i,d' i) (d k) hpre (hS k) hdis
      have hU : (⋃i,A' i)∪A k=⋃i,A i := by
        ext w
        simp only [Set.mem_union,Set.mem_iUnion]
        constructor
        · rintro (⟨i,hi⟩|hk)
          · exact ⟨i.castSucc,hi⟩
          · exact ⟨k,hk⟩
        · rintro ⟨i,hi⟩
          induction i using Fin.lastCases with
          | last => exact Or.inr hi
          | cast i => exact Or.inl ⟨i,hi⟩
      rw [hU] at hjoint
      rw [Fin.sum_univ_castSucc,Fin.sum_univ_castSucc]
      exact hjoint

#print axioms adjustable_chain
#print axioms fixed_path_switch
#print axioms signed_chain
end VivianPortFlow
