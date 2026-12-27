import VivianWedge263
import VivianTruncatedPocket262
namespace Vivian263
open Finset SimpleGraph Vivian262
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

def NoDyadic {A : Type*} (G : SimpleGraph A) : Prop :=
  ¬∃k : Nat,2≤k∧∃ v : A,∃p : G.Walk v v,p.IsCycle∧p.length=2^k

def NoSmaller (n : Nat) : Prop :=
  ∀m : Nat,0<m→m<n→∀J : SimpleGraph (Fin m),
    (∀v,3≤J.degree v)→¬NoDyadic J

theorem induced_degree_eq (G : SimpleGraph V) (X : Finset V) (v : X) :
    (G.induce (↑X:Set V)).degree v = dIn G X v.val := by
  classical
  rw [←SimpleGraph.card_neighborFinset_eq_degree]
  unfold dIn
  apply Finset.card_bij (fun u _=>u.val)
  · intro u hu
    exact Finset.mem_filter.mpr ⟨u.property,((G.induce (↑X:Set V)).mem_neighborFinset _ _).mp hu⟩
  · intro u hu u' hu' he
    exact Subtype.ext he
  · intro u hu
    obtain ⟨hu,ha⟩ := Finset.mem_filter.mp hu
    exact ⟨⟨u,hu⟩,((G.induce (↑X:Set V)).mem_neighborFinset _ _).mpr ha,rfl⟩

theorem noDyadic_induced (G : SimpleGraph V) (X : Finset V) (h : NoDyadic G) :
    NoDyadic (G.induce (↑X:Set V)) := by
  rintro ⟨k,hk,v,p,hp,hl⟩
  let f : G.induce (↑X:Set V)→g G := ⟨Subtype.val,fun h=>h⟩
  exact h ⟨k,hk,v.val,p.map f,hp.map Subtype.val_injective,by rw [Walk.length_map,hl]⟩

theorem no_smaller_on_any_type {A : Type*} [Fintype A] [DecidableEq A]
    {n : Nat} (hMin : NoSmaller n) (hpos : 0<Fintype.card A) (hsmall : Fintype.card A<n)
    (G : SimpleGraph A) (hNo : NoDyadic G) (hd : ∀v,3≤G.degree v) : False := by
  classical
  let e := Fintype.equivFin A
  let J := G.comap e.symm
  have hIso : J≃g G := Iso.comap e.symm G
  apply hMin _ hpos hsmall J (fun v=>by rw [←hIso.degree_eq];exact hd _) 
  rintro ⟨k,hk,v,p,hp,hl⟩
  exact hNo ⟨k,hk,hIso v,p.map hIso.toHom,hp.map hIso.injective,by rw [Walk.length_map,hl]⟩

/-- A physical induced set of total truncated deficit at most one
supplies a min-degree-three comparison on at most twice its order
minus one. This applies even when the original host has large
degrees or many physical cut edges. -/
theorem small_deficit_comparison (G : SimpleGraph V) (X : Finset V)
    (hx : X.Nonempty) (hb : bDef G X≤1) (hNo : NoDyadic G) :
    ∃n : Nat,0<n∧n≤2*X.card-1∧∃J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)∧NoDyadic J := by
  classical
  let K := G.induce (↑X:Set V)
  have hKNo : NoDyadic K := noDyadic_induced G X hNo
  have hKcard : Fintype.card X=X.card := Fintype.card_coe X
  have hpos := Finset.card_pos.mpr hx
  have hterm : ∀v∈X,3-dIn G X v≤1 := by
    intro v hv
    have hsum : 3-dIn G X v≤∑u∈X,(3-dIn G X u) :=
      Finset.single_le_sum (f:=fun u=>3-dIn G X u) (fun u _=>Nat.zero_le _) hv
    exact hsum.trans hb
  by_cases h3 : ∀v∈X,3≤dIn G X v
  · let e := Fintype.equivFin X
    let J := K.comap e.symm
    have hIso : J≃g K := Iso.comap e.symm K
    refine ⟨Fintype.card X,by omega,by omega,J,?_,?_⟩
    · intro v
      rw [← hIso.degree_eq,induced_degree_eq]
      exact h3 _ (hIso v).property
    · rintro ⟨k,hk,v,p,hp,hl⟩
      exact hKNo ⟨k,hk,hIso v,p.map hIso.toHom,hp.map hIso.injective,by rw [Walk.length_map,hl]⟩
  · push Not at h3
    obtain ⟨v,hv,hvd⟩ := h3
    let q : X := ⟨v,hv⟩
    have hq : 2≤K.degree q := by
      rw [induced_degree_eq]
      have := hterm v hv
      exact (by change 2≤dIn G X v;omega)
    have hothers : ∀w:X,w≠q→3≤K.degree w := by
      intro w hw
      rw [induced_degree_eq]
      have hne : w.val≠v := fun h=>hw (Subtype.ext h)
      have hs := Finset.sum_erase_add (s:=X) (f:=fun u=>3-dIn G X u) hv
      have ht := Finset.single_le_sum (s:=X.erase v) (f:=fun u=>3-dIn G X u)
        (fun _ _=>Nat.zero_le _) (Finset.mem_erase.mpr ⟨hne,w.property⟩)
      change (∑u∈X,(3-dIn G X u))≤1 at hb
      omega
    obtain ⟨n,hn,hsize,J,hJ,hN⟩ := one_defect_wedge K q hq hothers hKNo
    have hKcard' : Fintype.card (↥(↑X:Set V))=X.card := Fintype.card_coe X
    rw [hKcard'] at hsize
    exact ⟨n,hn,by omega,J,hJ,hN⟩

/-- A minimum-order counterexample must expose at least two weak
outside labels from every small enough nonempty vertex set. -/
theorem minimum_requires_two_weak_contacts (G : SimpleGraph V) (U : Finset V)
    (hU : U.Nonempty) (hd : ∀v,3≤G.degree v) (hNo : NoDyadic G)
    (hMin : NoSmaller (Fintype.card V))
    (hsize : 2*(U.card+(Nat.choose U.card 2+2)/3)-1<Fintype.card V) :
    2≤(weakContacts G Finset.univ U).card := by
  classical
  by_contra hh
  have hweak : (weakContacts G Finset.univ U).card≤1 := by omega
  have h4 : ¬∃v : V,∃p : G.Walk v v,p.IsCycle∧p.length=4 := by
    intro h
    exact hNo ⟨2,by decide,h⟩
  have hFull : ∀v∈U,3≤dIn G Finset.univ v := by
    intro v hv
    unfold dIn
    rw [←SimpleGraph.neighborFinset_eq_filter]
    exact hd v
  obtain ⟨hb,hs⟩ := small_weak_contact_pocket G Finset.univ U (Finset.subset_univ _) hFull h4 hweak
  let X := U∪paid G Finset.univ U
  have hx : X.Nonempty := hU.mono Finset.subset_union_left
  obtain ⟨n,hn,hn',J,hJ,hJNo⟩ := small_deficit_comparison G X hx hb hNo
  change X.card≤U.card+(Nat.choose U.card 2+2)/3 at hs
  exact hMin n hn (by omega) J hJ hJNo

#print axioms small_deficit_comparison
#print axioms minimum_requires_two_weak_contacts
end Vivian263
