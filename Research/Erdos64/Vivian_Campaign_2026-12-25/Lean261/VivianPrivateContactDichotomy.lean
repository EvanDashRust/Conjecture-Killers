import VivianHighIncidencePeeling
namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def privateHighContacts (G : SimpleGraph V) (W : Finset V) : Finset V :=
  (highContacts G W).filter (fun v=>degIn G (highCore G W) v=1)

noncomputable def sharedHighContacts (G : SimpleGraph V) (W : Finset V) : Finset V :=
  (highContacts G W).filter (fun v=>2≤degIn G (highCore G W) v)

theorem high_contacts_positive (G : SimpleGraph V) (W : Finset V) {v : V}
    (hv : v∈highContacts G W) : 0<degIn G (highCore G W) v := by
  obtain ⟨_,_,u,hu,ha⟩ := Finset.mem_filter.mp hv
  exact Finset.card_pos.mpr ⟨u,Finset.mem_filter.mpr ⟨hu,ha⟩⟩

theorem high_contacts_partition (G : SimpleGraph V) (W : Finset V) :
    (highContacts G W).card=(privateHighContacts G W).card+(sharedHighContacts G W).card := by
  classical
  have he : (highContacts G W).filter (fun v=>¬degIn G (highCore G W) v=1)=sharedHighContacts G W := by
    ext v
    simp only [sharedHighContacts,Finset.mem_filter]
    exact ⟨fun ⟨h,hne⟩=>⟨h,by have := high_contacts_positive G W h;omega⟩,fun ⟨h,hd⟩=>⟨h,by omega⟩⟩
  have h := Finset.card_filter_add_card_filter_not (s:=highContacts G W)
    (p:=fun v=>degIn G (highCore G W) v=1)
  rw [he] at h
  exact h.symm

/-- Shared cubic contacts cannot hide arbitrarily large high-degree
incidence at a small number of hubs. This holds even for arbitrary
maximum degree and does not require high vertices to be independent. -/
theorem shared_contacts_le_four_high (G : SimpleGraph V) (W : Finset V)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
      (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k)) :
    (sharedHighContacts G W).card≤4*(highCore G W).card := by
  let H := highCore G W
  let L := sharedHighContacts G W
  have hsep : Disjoint H L := by
    rw [Finset.disjoint_left]
    intro v hv hv'
    have hdeg := (Finset.mem_filter.mp hv).2
    have hd := (Finset.mem_filter.mp (Finset.mem_filter.mp hv').1).2.1
    omega
  have hmax : ∀v∈L,degIn G H v≤3 := by
    intro v hv
    have h := degIn_mono G (Finset.subset_univ H) v
    rw [degIn_univ] at h
    have hd := (Finset.mem_filter.mp (Finset.mem_filter.mp hv).1).2.1
    omega
  have hc := minimum_incidence_peeling_bound G hNo hMin H L hsep hmax
  rw [crossInc_comm] at hc
  have hmin : 2*L.card≤crossInc G L H := by
    unfold crossInc
    calc _ = ∑_v∈L,2 := by simp [Nat.mul_comm]
      _ ≤ _ := Finset.sum_le_sum (fun v hv=>(Finset.mem_filter.mp hv).2)
  change L.card≤4*H.card
  omega

/-- Pass 260's linear incidence theorem now splits into two genuine
physical alternatives, without any upper bound on internal degrees:
linearly many distinct internal high vertices, or linearly many
cubic vertices having exactly one internal high neighbor. -/
theorem eventual_high_or_private_contact :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      (W.card:ℝ)/2 <
      (1+4*(4:ℝ)^cubicDeepRadius)*(highCore (subG G W) W).card+
      (4:ℝ)^cubicDeepRadius*(privateHighContacts (subG G W) W).card := by
  obtain ⟨N,hN⟩ := eventual_internal_high_incidence
  refine ⟨N,?_⟩
  intro V _ _ G W hn hw horder hNo hMin
  let J := subG G W
  have hNoJ : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k) := by
    rintro ⟨k,hk,v,p,hp,hl⟩
    exact hNo ⟨k,hk,v,p.mapLe (subG_le G W),hp.mapLe _,by simpa using hl⟩
  have hc := (hN G W hn hw horder hNo hMin).1
  have hp := high_contacts_partition J W
  have hs := shared_contacts_le_four_high J W hNoJ hMin
  have hb : ((highContacts J W).card:ℝ)≤(privateHighContacts J W).card+4*(highCore J W).card := by
    exact_mod_cast (show (highContacts J W).card≤(privateHighContacts J W).card+4*(highCore J W).card by omega)
  have hm := mul_le_mul_of_nonneg_left hb (show 0≤(4:ℝ)^cubicDeepRadius by positivity)
  change (W.card:ℝ)/2<(highCore J W).card+(4:ℝ)^cubicDeepRadius*(highContacts J W).card at hc
  change (W.card:ℝ)/2<(1+4*(4:ℝ)^cubicDeepRadius)*(highCore J W).card+(4:ℝ)^cubicDeepRadius*(privateHighContacts J W).card
  nlinarith only [hc,hm]

#print axioms shared_contacts_le_four_high
#print axioms eventual_high_or_private_contact
end VivianPortFlow

namespace VivianPortFlow
open Finset SimpleGraph TheoremC Erdos64Vivian
open scoped Classical BigOperators
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def cleanPrivateContacts (G : SimpleGraph V) (W : Finset V) : Finset V :=
  (privateHighContacts G W).filter (fun v=>v∉lowContacts G W)

theorem private_contact_clean_loss (G : SimpleGraph V) (W : Finset V) :
    (privateHighContacts G W).card≤(cleanPrivateContacts G W).card+2*deficit G W := by
  classical
  have hcover : privateHighContacts G W⊆cleanPrivateContacts G W∪lowContacts G W := by
    intro v hv
    by_cases h : v∈lowContacts G W
    · exact Finset.mem_union_right _ h
    · exact Finset.mem_union_left _ (Finset.mem_filter.mpr ⟨hv,h⟩)
  have h1 := Finset.card_le_card hcover
  have h2 := Finset.card_union_le (cleanPrivateContacts G W) (lowContacts G W)
  have h3 := lowContacts_card_le_twice_low G W
  have h4 := lowCore_card_le_deficit G W
  omega

/-- Private cubic contacts can be cleaned of all low-degree neighbors.
The resulting centers have exactly one high internal neighbor and
two distinct cubic internal neighbors, giving real branch extensions. -/
theorem clean_private_physical_neighbors (G : SimpleGraph V) (W : Finset V)
    (hSupp : SupportedOn G W) {v : V} (hv : v∈cleanPrivateContacts G W) :
    ∃h x y : V,h∈highCore G W ∧ G.Adj v h ∧ G.Adj v x ∧ G.Adj v y ∧
      x∈W ∧ y∈W ∧ G.degree x=3 ∧ G.degree y=3 ∧ x≠y := by
  classical
  have hP := (Finset.mem_filter.mp hv).1
  have hL := (Finset.mem_filter.mp hv).2
  obtain ⟨hC,hcount⟩ := Finset.mem_filter.mp hP
  obtain ⟨hvW,hvdeg,h,hh,hvh⟩ := Finset.mem_filter.mp hC
  let E := G.neighborFinset v
  have hE : E.card=3 := hvdeg
  have hhE : h∈E := (G.mem_neighborFinset v h).mpr hvh
  have hErase : (E.erase h).card=2 := by rw [Finset.card_erase_of_mem hhE,hE]
  obtain ⟨x,y,hxy,hEq⟩ := Finset.card_eq_two.mp hErase
  have hxE : x∈E.erase h := by rw [hEq];simp
  have hyE : y∈E.erase h := by rw [hEq];simp
  have hx := Finset.mem_erase.mp hxE
  have hy := Finset.mem_erase.mp hyE
  have hxa := (G.mem_neighborFinset v x).mp hx.2
  have hya := (G.mem_neighborFinset v y).mp hy.2
  have hgood : ∀u, G.Adj v u→u≠h→u∈W∧G.degree u=3 := by
    intro u ha hne
    have hu := (hSupp ha).2
    refine ⟨hu,?_⟩
    by_contra hneq
    rcases lt_or_gt_of_ne hneq with hlow|hhigh
    · exact hL (Finset.mem_filter.mpr ⟨hvW,hvdeg,u,Finset.mem_filter.mpr ⟨hu,hlow⟩,ha⟩)
    · have huH : u∈highCore G W := Finset.mem_filter.mpr ⟨hu,by omega⟩
      have hsub : ({u,h}:Finset V)⊆(highCore G W).filter (fun a=>G.Adj v a) := by
        intro z hz
        simp at hz
        rcases hz with rfl|rfl
        · exact Finset.mem_filter.mpr ⟨huH,ha⟩
        · exact Finset.mem_filter.mpr ⟨hh,hvh⟩
      have hcard := Finset.card_le_card hsub
      have htwo : ({u,h}:Finset V).card=2 := by simp [hne]
      change ((highCore G W).filter (fun a=>G.Adj v a)).card=1 at hcount
      omega
  obtain ⟨hxW,hxd⟩ := hgood x hxa hx.1
  obtain ⟨hyW,hyd⟩ := hgood y hya hy.1
  exact ⟨h,x,y,hh,hvh,hxa,hya,hxW,hyW,hxd,hyd,hxy⟩

theorem eventual_high_or_clean_private :
    ∃ N : Nat,∀ {V : Type*} [Fintype V] [DecidableEq V]
      (G : SimpleGraph V) (W : Finset V),N≤W.card→MinimalCore G W→
      2222<Fintype.card V→
      (¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))→
      (∀n : Nat,0<n→n<Fintype.card V→∀K : SimpleGraph (Fin n),
        (∀v,3≤K.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen K (2^k))→
      (W.card:ℝ)/4 <
      (1+4*(4:ℝ)^cubicDeepRadius)*(highCore (subG G W) W).card+
      (4:ℝ)^cubicDeepRadius*(cleanPrivateContacts (subG G W) W).card := by
  obtain ⟨N₁,hN₁⟩ := eventual_high_or_private_contact
  obtain ⟨N₂,hN₂⟩ := eventually_deficit_negligible (cubicDeepRadius+1)
  refine ⟨max N₁ N₂,?_⟩
  intro V _ _ G W hn hw horder hNo hMin
  let J := subG G W
  have h := hN₁ G W ((le_max_left _ _).trans hn) hw horder hNo hMin
  have hd := hN₂ J W ((le_max_right _ _).trans hn) (minimalCore_induced_host G hw)
  rw [pow_add] at hd
  norm_num at hd
  have hl : ((privateHighContacts J W).card:ℝ)≤(cleanPrivateContacts J W).card+2*(deficit J W:ℝ) := by
    exact_mod_cast private_contact_clean_loss J W
  have hm := mul_le_mul_of_nonneg_left hl (show 0≤(4:ℝ)^cubicDeepRadius by positivity)
  change (W.card:ℝ)/2<(1+4*(4:ℝ)^cubicDeepRadius)*(highCore J W).card+(4:ℝ)^cubicDeepRadius*(privateHighContacts J W).card at h
  change (W.card:ℝ)/4<(1+4*(4:ℝ)^cubicDeepRadius)*(highCore J W).card+(4:ℝ)^cubicDeepRadius*(cleanPrivateContacts J W).card
  have hnon : 0≤(4:ℝ)^cubicDeepRadius*(deficit J W:ℝ) := by positivity
  nlinarith only [h,hd,hm,hnon]

#print axioms clean_private_physical_neighbors
#print axioms eventual_high_or_clean_private
end VivianPortFlow
