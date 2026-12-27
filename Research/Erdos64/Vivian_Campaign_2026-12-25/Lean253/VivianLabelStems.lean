import VivianPieceFromStems
namespace Erdos64Vivian
open Finset SimpleGraph TheoremC
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The full set of five exit incidences is enumerated, so center fibers
have exactly two, one, and two members, respectively. -/
theorem cubic_exit_center_permutation (G : SimpleGraph V) (a b c : V)
    (hab : a≠b) (hbc : b≠c) (hac : a≠c)
    (heab : G.Adj a b) (hebc : G.Adj b c) (hnac : ¬G.Adj a c)
    (hda : G.degree a=3) (hdb : G.degree b=3) (hdc : G.degree c=3)
    (center e : Fin 5→V) (heI : Function.Injective e)
    (heB : ∀i,e i∈vertexBoundary G {a,b,c})
    (hcenter : ∀i,center i∈({a,b,c}:Finset V)∧G.Adj (center i) (e i)) :
    ∃ ρ : Equiv.Perm (Fin 5),
      center (ρ 0)=a ∧ center (ρ 1)=a ∧ center (ρ 2)=b ∧
      center (ρ 3)=c ∧ center (ρ 4)=c := by
  classical
  let C : Finset V := {a,b,c}
  let E := orientedCut G C
  let f : Fin 5→V×V := fun i=>(center i,e i)
  have hE : E.card=5 := cubic_path_five_cut_edges G a b c hab hbc hac heab hebc hnac hda hdb hdc
  have hf : ∀i,f i∈E := fun i=>mem_orientedCut.mpr ⟨(hcenter i).1,(mem_vertexBoundary.mp (heB i)).1,(hcenter i).2⟩
  have hfI : Function.Injective f := fun i j h=>heI (congrArg Prod.snd h)
  have hfSurj : ∀x∈E,∃i,f i=x := by
    have hsub : Finset.univ.image f ⊆ E := by
      intro v hv
      obtain ⟨i,_,rfl⟩ := Finset.mem_image.mp hv
      exact hf i
    have hcard : (Finset.univ.image f).card=5 := by rw [Finset.card_image_of_injective _ hfI,Finset.card_univ,Fintype.card_fin]
    have heq := Finset.eq_of_subset_of_card_le hsub (by omega : E.card≤(Finset.univ.image f).card)
    intro x hx
    obtain ⟨i,_,hi⟩ := Finset.mem_image.mp (heq ▸ hx)
    exact ⟨i,hi⟩
  have hcount : ∀u∈C, (Finset.univ.filter (fun i=>center i=u)).card =
      (G.neighborFinset u \ C).card := by
    intro u hu
    apply Finset.card_bij (fun i _=>e i)
    · intro i hi
      have hci := (Finset.mem_filter.mp hi).2
      exact Finset.mem_sdiff.mpr ⟨(SimpleGraph.mem_neighborFinset G u (e i)).mpr (hci ▸ (hcenter i).2),(mem_vertexBoundary.mp (heB i)).1⟩
    · intro i hi j hj he
      exact heI he
    · intro v hv
      have hv' := Finset.mem_sdiff.mp hv
      obtain ⟨i,hi⟩ := hfSurj (u,v) (mem_orientedCut.mpr ⟨hu,hv'.2,(SimpleGraph.mem_neighborFinset G u v).mp hv'.1⟩)
      exact ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_univ _,congrArg Prod.fst hi⟩,congrArg Prod.snd hi⟩
  have hinner : ∀u, (G.neighborFinset u ∩ C).card=degIn G C u := by
    intro u
    unfold degIn
    congr 1
    ext v
    simp [and_comm]
  have hdeg := three_path_center_degrees G a b c hab hbc hac heab hebc hnac
  let A := Finset.univ.filter (fun i=>center i=a)
  let Bf := Finset.univ.filter (fun i=>center i=b)
  let Cc := Finset.univ.filter (fun i=>center i=c)
  have hA : A.card=2 := by
    have h1 := hcount a (by simp [C])
    have h2 := Finset.card_sdiff_add_card_inter (G.neighborFinset a) C
    rw [hinner,SimpleGraph.card_neighborFinset_eq_degree,hda,hdeg.1] at h2
    dsimp [A];omega
  have hB : Bf.card=1 := by
    have h1 := hcount b (by simp [C])
    have h2 := Finset.card_sdiff_add_card_inter (G.neighborFinset b) C
    rw [hinner,SimpleGraph.card_neighborFinset_eq_degree,hdb,hdeg.2.1] at h2
    dsimp [Bf];omega
  have hC : Cc.card=2 := by
    have h1 := hcount c (by simp [C])
    have h2 := Finset.card_sdiff_add_card_inter (G.neighborFinset c) C
    rw [hinner,SimpleGraph.card_neighborFinset_eq_degree,hdc,hdeg.2.2] at h2
    dsimp [Cc];omega
  obtain ⟨i0,i1,h01,hAf⟩ := Finset.card_eq_two.mp hA
  obtain ⟨i2,hBf⟩ := Finset.card_eq_one.mp hB
  obtain ⟨i3,i4,h34,hCf⟩ := Finset.card_eq_two.mp hC
  have ha0 : center i0=a := (Finset.mem_filter.mp (show i0∈A by rw [hAf];simp)).2
  have ha1 : center i1=a := (Finset.mem_filter.mp (show i1∈A by rw [hAf];simp)).2
  have hb2 : center i2=b := (Finset.mem_filter.mp (show i2∈Bf by rw [hBf];simp)).2
  have hc3 : center i3=c := (Finset.mem_filter.mp (show i3∈Cc by rw [hCf];simp)).2
  have hc4 : center i4=c := (Finset.mem_filter.mp (show i4∈Cc by rw [hCf];simp)).2
  let g : Fin 5→Fin 5 := ![i0,i1,i2,i3,i4]
  have hg : Function.Injective g := by
    intro i j hij
    fin_cases i <;> fin_cases j <;> simp [g] at hij ⊢ <;>
      first | exact (h01 hij).elim | exact (h01 hij.symm).elim |
        exact (h34 hij).elim | exact (h34 hij.symm).elim |
        (exfalso; have h := congrArg center hij; simp [ha0,ha1,hb2,hc3,hc4,hab,hab.symm,hbc,hbc.symm,hac,hac.symm] at h)
  let ρ := Equiv.ofBijective g ⟨hg,Finite.injective_iff_surjective.mp hg⟩
  exact ⟨ρ,ha0,ha1,hb2,hc3,hc4⟩

#print axioms cubic_exit_center_permutation
end Erdos64Vivian
