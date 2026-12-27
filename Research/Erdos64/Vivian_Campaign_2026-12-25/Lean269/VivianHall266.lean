import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Combinatorics.SimpleGraph.Finite

namespace Vivian266
open scoped BigOperators Classical
open Finset
set_option maxHeartbeats 5000000
set_option linter.unusedSectionVars false

variable {H C : Type*} [Fintype H] [DecidableEq H] [DecidableEq C]

/-- Arbitrary finite quota slots, including variable quotas per source. -/
abbrev Slot (q : H → Nat) := Σ h : H, Fin (q h)

def slotFoot {q : H → Nat} (S : Finset (Slot q)) : Finset H :=
  S.image Sigma.fst

lemma slotFoot_nonempty {q : H → Nat} {S : Finset (Slot q)} (h : S.Nonempty) :
    (slotFoot S).Nonempty := h.image _

lemma slot_card_le {q : H → Nat} (S : Finset (Slot q)) :
    S.card ≤ ∑ h ∈ slotFoot S, q h := by
  calc
    S.card ≤ ((slotFoot S).sigma (fun h => (univ : Finset (Fin (q h))))).card := by
      apply card_le_card
      intro s hs
      exact mem_sigma.mpr ⟨mem_image_of_mem Sigma.fst hs,mem_univ _⟩
    _ = _ := by simp [card_sigma]

lemma slot_union {q : H → Nat} (N : H → Finset C) (S : Finset (Slot q)) :
    S.biUnion (fun s => N s.1) = (slotFoot S).biUnion N := by
  ext c
  simp only [mem_biUnion,slotFoot,mem_image]
  constructor
  · rintro ⟨s,hs,hc⟩
    exact ⟨s.1,⟨s,hs,rfl⟩,hc⟩
  · rintro ⟨h,⟨s,hs,he⟩,hc⟩
    exact ⟨s,hs,he ▸ hc⟩

lemma biUnion_diff (N : H → Finset C) (A : Finset H) (F : Finset C) :
    A.biUnion (fun h => N h \ F) = A.biUnion N \ F := by
  ext c
  simp only [mem_biUnion,mem_sdiff]
  constructor
  · rintro ⟨h,hh,hc,hf⟩
    exact ⟨⟨h,hh,hc⟩,hf⟩
  · rintro ⟨⟨h,hh,hc⟩,hf⟩
    exact ⟨h,hh,hc,hf⟩

/-- Hall with both an arbitrary forbidden set and a reserve of extra quota
slots. The total budget splits between the two demands. -/
theorem reserveHall (N : H → Finset C) (q extra : H → Nat) (F : Finset C) (r : Nat)
    (hexpand : ∀ A : Finset H,A.Nonempty→(∑ h ∈ A, q h)+r≤(A.biUnion N).card)
    (hbudget : F.card+(∑ h ∈ (univ : Finset H), extra h)≤r) :
    ∃ f : Slot (fun h=>q h+extra h) → C, Function.Injective f ∧
      ∀ s, f s∈N s.1 ∧ f s∉F := by
  let q' : H → Nat := fun h=>q h+extra h
  have hHall : ∀ S : Finset (Slot q'), S.card≤(S.biUnion (fun s=>N s.1 \ F)).card := by
    intro S
    by_cases hS : S.Nonempty
    · let A := slotFoot S
      have hA : A.Nonempty := slotFoot_nonempty hS
      have hcard := slot_card_le S
      change S.card≤∑ h∈A,(q h+extra h) at hcard
      rw [sum_add_distrib] at hcard
      have he : (∑ h∈A,extra h)≤∑ h∈(univ : Finset H),extra h :=
        by
          have hm : A.sigma (fun h=>(univ : Finset (Fin (extra h)))) ⊆
              (univ : Finset H).sigma (fun h=>(univ : Finset (Fin (extra h)))) :=
            sigma_mono (subset_univ A) (fun _=>Subset.rfl)
          simpa [card_sigma] using card_le_card hm
      have hE := hexpand A hA
      have hd := card_le_card_sdiff_add_card (s:=A.biUnion N) (t:=F)
      rw [slot_union (fun h=>N h \ F) S,biUnion_diff]
      change S.card≤(A.biUnion N \ F).card
      omega
    · have he : S=∅ := not_nonempty_iff_eq_empty.mp hS
      simp [he]
  obtain ⟨f,hf,hmem⟩ := (Finset.all_card_le_biUnion_card_iff_existsInjective'
    (fun s : Slot q'=>N s.1 \ F)).mp hHall
  exact ⟨f,hf,fun s=>mem_sdiff.mp (hmem s)⟩

/-- Exact number of incident choices into a selected source family. -/
def contacts (N : H → Finset C) (A : Finset H) (c : C) : Nat :=
  (A.filter (fun h=>c∈N h)).card

lemma contacts_pos {N : H → Finset C} {A : Finset H} {c : C} (hc : c∈A.biUnion N) :
    1≤contacts N A c := by
  obtain ⟨h,hh,hc⟩ := mem_biUnion.mp hc
  have hn : (A.filter (fun h=>c∈N h)).Nonempty := ⟨h,mem_filter.mpr ⟨hh,hc⟩⟩
  exact card_pos.mpr hn

/-- Double-count the physical incidence relation, with no regularity assumptions. -/
theorem contact_sum (N : H → Finset C) (A : Finset H) :
    (∑ h ∈ A,(N h).card) = ∑ c ∈ A.biUnion N,contacts N A c := by
  classical
  calc
    _ = ∑ h ∈ A, ∑ c ∈ A.biUnion N, if c∈N h then 1 else 0 := by
      apply sum_congr rfl
      intro h hh
      rw [←sum_filter]
      have he : (A.biUnion N).filter (fun c=>c∈N h)=N h := by
        ext c
        simp only [mem_filter]
        exact ⟨And.right,fun hc=>⟨mem_biUnion.mpr ⟨h,hh,hc⟩,hc⟩⟩
      rw [he]
      simp
    _ = ∑ c ∈ A.biUnion N, ∑ h ∈ A, if c∈N h then 1 else 0 := sum_comm
    _ = _ := by
      apply sum_congr rfl
      intro c hc
      rw [←sum_filter]
      simp [contacts]

/-- Net contacts count each shared neighbor with its multiplicity minus one. -/
def excess (N : H → Finset C) (A : Finset H) : Nat :=
  ∑ c ∈ A.biUnion N, (contacts N A c-1)

theorem contact_accounting (N : H → Finset C) (A : Finset H) :
    (∑ h ∈ A,(N h).card) = (A.biUnion N).card+excess N A := by
  rw [contact_sum]
  unfold excess
  rw [card_eq_sum_ones,←sum_add_distrib]
  apply sum_congr rfl
  intro c hc
  have h := contacts_pos hc
  omega

/-- At target degree at most three, the excess is exactly m2+2*m3. -/
theorem excess_two_three (N : H → Finset C) (A : Finset H)
    (hcap : ∀ c∈A.biUnion N,contacts N A c≤3) :
    excess N A = ((A.biUnion N).filter (fun c=>contacts N A c=2)).card +
      2*((A.biUnion N).filter (fun c=>contacts N A c=3)).card := by
  classical
  unfold excess
  simp only [card_eq_sum_ones, mul_sum]
  rw [sum_filter,sum_filter,←sum_add_distrib]
  apply sum_congr rfl
  intro c hc
  have hp := contacts_pos hc
  have hle := hcap c hc
  by_cases h2 : contacts N A c=2 <;> by_cases h3 : contacts N A c=3 <;> simp [h2,h3] <;> omega

/-- Capacity controls the physical neighborhood, with a genuine reserve. -/
theorem capacity_reserve (N : H → Finset C) (A : Finset H) (r : Nat)
    (hdeg : ∀ h∈A,2≤(N h).card)
    (hcap : excess N A+r≤2*A.card) :
    (∑ h∈A,((N h).card-2))+r ≤ (A.biUnion N).card := by
  have hsum := contact_accounting N A
  have hq : (∑ h∈A,(N h).card)=(∑ h∈A,((N h).card-2))+2*A.card := by
    have htwo : (∑ h∈A,(2:Nat))=2*A.card := by simp [Nat.mul_comm]
    rw [←htwo,←sum_add_distrib]
    apply sum_congr rfl
    intro h hh
    have := hdeg h hh
    omega
  omega

/-- Main finite assignment: quota degree minus two, with two total reserved
slots allocated to removals and arbitrary extra copies. -/
theorem physical_quota_reserve (N : H → Finset C)
    (hdeg : ∀ h,2≤(N h).card)
    (hcap : ∀ A : Finset H,A.Nonempty→excess N A+2≤2*A.card)
    (extra : H → Nat) (F : Finset C)
    (hb : F.card+(∑ h∈(univ : Finset H),extra h)≤2) :
    ∃ f : Slot (fun h=>(N h).card-2+extra h) → C, Function.Injective f ∧
      ∀ s,f s∈N s.1∧f s∉F := by
  apply reserveHall N (fun h=>(N h).card-2) extra F 2 _ hb
  intro A hA
  exact capacity_reserve N A 2 (fun h _=>hdeg h) (hcap A hA)


/-- Exact localized reserve. Only excluded vertices actually in the
neighborhood of a source subset consume that subset's reserve. -/
theorem localReserveHall (N : H → Finset C) (q extra : H → Nat) (F : Finset C)
    (hlocal : ∀ A : Finset H,A.Nonempty→
      (∑ h∈A,q h)+(∑ h∈A,extra h)+(F∩A.biUnion N).card≤(A.biUnion N).card) :
    ∃ f : Slot (fun h=>q h+extra h) → C, Function.Injective f ∧
      ∀ s,f s∈N s.1∧f s∉F := by
  let q' : H → Nat := fun h=>q h+extra h
  have hHall : ∀ S : Finset (Slot q'),S.card≤(S.biUnion (fun s=>N s.1 \ F)).card := by
    intro S
    by_cases hS : S.Nonempty
    · let A := slotFoot S
      have hA : A.Nonempty := slotFoot_nonempty hS
      have hcard := slot_card_le S
      change S.card≤∑ h∈A,(q h+extra h) at hcard
      rw [sum_add_distrib] at hcard
      have hE := hlocal A hA
      rw [slot_union (fun h=>N h \ F) S,biUnion_diff]
      change S.card≤(A.biUnion N \ F).card
      rw [card_sdiff]
      omega
    · have he := not_nonempty_iff_eq_empty.mp hS
      simp [he]
  obtain ⟨f,hf,hm⟩ := (Finset.all_card_le_biUnion_card_iff_existsInjective'
    (fun s : Slot q'=>N s.1 \ F)).mp hHall
  exact ⟨f,hf,fun s=>mem_sdiff.mp (hm s)⟩

/-- Three-site avoidance on a locally stronger two-reserve family:
singletons need only two reserved neighbors, larger source subsets three. -/
theorem three_forbidden_local (N : H → Finset C) (F : Finset C)
    (hdeg : ∀ h,2≤(N h).card)
    (hbig : ∀ A : Finset H,2≤A.card→excess N A+3≤2*A.card)
    (hF : F.card≤3) (hSingle : ∀ h,(F∩N h).card≤2) :
    ∃ f : Slot (fun h=>(N h).card-2) → C,Function.Injective f∧
      ∀ s,f s∈N s.1∧f s∉F := by
  let q : H → Nat := fun h=>(N h).card-2
  have hlocal : ∀ A : Finset H,A.Nonempty→
      (∑ h∈A,q h)+(∑ h∈A,(0:Nat))+(F∩A.biUnion N).card≤(A.biUnion N).card := by
    intro A hA
    by_cases hb : 2≤A.card
    · have hc := capacity_reserve N A 3 (fun h _=>hdeg h) (hbig A hb)
      have hi : (F∩A.biUnion N).card≤F.card := card_le_card inter_subset_left
      simp only [sum_const_zero,add_zero]
      change (∑ h∈A,((N h).card-2))+(F∩A.biUnion N).card≤(A.biUnion N).card
      omega
    · have ha : A.card=1 := by have := card_pos.mpr hA; omega
      obtain ⟨h,rfl⟩ := card_eq_one.mp ha
      simp only [sum_singleton,singleton_biUnion,add_zero,q]
      have := hSingle h
      have := hdeg h
      omega
  obtain ⟨f,hf,hm⟩ := localReserveHall N q (fun _=>0) F hlocal
  simpa [q] using ⟨f,hf,hm⟩


/-- Direct physical graph specialization. The assigned vertices are actual
distinct sites in the cubic exterior, not quotient positions. -/
theorem graph_neighbor_reserve {V : Type*} (G : SimpleGraph V) [DecidableEq V]
    [DecidableRel G.Adj] (A B : Finset V)
    (hdisj : Disjoint A B)
    (N : ↥A → Finset ↥B)
    (hexact : ∀ (a : ↥A) (b : ↥B), b∈N a↔G.Adj a.val b.val)
    (hdeg : ∀ a,2≤(N a).card)
    (hcap : ∀ S : Finset (↥A),S.Nonempty→excess N S+2≤2*S.card)
    (extra : ↥A→Nat) (F : Finset (↥B))
    (hb : F.card+(∑ a∈(univ : Finset (↥A)),extra a)≤2) :
    ∃ f : Slot (fun a=>(N a).card-2+extra a) → V,Function.Injective f ∧
      ∀ s, f s∈B ∧ f s∉A ∧ G.Adj s.1.val (f s) ∧
        ∀ b : ↥B, b∈F→f s≠b.val := by
  obtain ⟨f,hf,hm⟩ := physical_quota_reserve N hdeg hcap extra F hb
  refine ⟨fun s=>(f s).val,Subtype.val_injective.comp hf,?_⟩
  intro s
  refine ⟨(f s).property,?_,(hexact s.1 (f s)).mp (hm s).1,?_⟩
  · intro h
    exact disjoint_left.mp hdisj h (f s).property
  · intro b hb he
    exact (hm s).2 ((Subtype.ext he).symm ▸ hb)


/-- Directly apply a weighted m2+2*m3 bound when exterior degree is at most three. -/
theorem weighted_capacity_quota (N : H → Finset C)
    (hdeg : ∀ h,2≤(N h).card)
    (hcap3 : ∀ A : Finset H,∀ c∈A.biUnion N,contacts N A c≤3)
    (hCW : ∀ A : Finset H,A.Nonempty→
      ((A.biUnion N).filter (fun c=>contacts N A c=2)).card+
      2*((A.biUnion N).filter (fun c=>contacts N A c=3)).card+2≤2*A.card)
    (extra : H → Nat) (F : Finset C)
    (hb : F.card+(∑ h∈(univ : Finset H),extra h)≤2) :
    ∃ f : Slot (fun h=>(N h).card-2+extra h) → C, Function.Injective f ∧
      ∀ s,f s∈N s.1∧f s∉F := by
  apply physical_quota_reserve N hdeg _ extra F hb
  intro A hA
  rw [excess_two_three N A (hcap3 A)]
  exact hCW A hA

/-- General local budget directly from actual multiplicity excess. -/
theorem incidence_local_quota (N : H → Finset C)
    (hdeg : ∀ h,2≤(N h).card) (extra : H → Nat) (F : Finset C)
    (hcap : ∀ A : Finset H,A.Nonempty→excess N A+(F∩A.biUnion N).card+
      (∑ h∈A,extra h)≤2*A.card) :
    ∃ f : Slot (fun h=>(N h).card-2+extra h) → C,Function.Injective f∧
      ∀ s,f s∈N s.1∧f s∉F := by
  apply localReserveHall N (fun h=>(N h).card-2) extra F
  intro A hA
  let r := (F∩A.biUnion N).card+(∑ h∈A,extra h)
  have hc : excess N A+r≤2*A.card := by have := hcap A hA; dsimp [r];omega
  have hs := capacity_reserve N A r (fun h _=>hdeg h) hc
  dsimp [r] at hs
  omega

/-- The local three-reserve profile follows from the small incidence bound,
plus CW-2 for size at least five, when both are available. No assertion
about the numerical value of the two-defect minimum enters this theorem. -/
theorem conditional_three_profile (N : H → Finset C) (F : Finset C)
    (hdeg : ∀ h,2≤(N h).card)
    (hsmall : ∀ A : Finset H,2≤A.card→A.card≤4→excess N A+3≤2*A.card)
    (hlarge : ∀ A : Finset H,5≤A.card→excess N A+4≤2*A.card)
    (hF : F.card≤3) (hSingle : ∀ h,(F∩N h).card≤2) :
    ∃ f : Slot (fun h=>(N h).card-2) → C,Function.Injective f∧
      ∀ s,f s∈N s.1∧f s∉F := by
  apply three_forbidden_local N F hdeg _ hF hSingle
  intro A hA
  by_cases h : A.card≤4
  · exact hsmall A hA h
  · have h' : 5≤A.card := by omega
    have := hlarge A h'
    omega

/-- Numerical paid-region consequence of the strong two-column incidence
inequality. M is an unspecified lower-bound threshold, not assumed 32. -/
theorem cw2_paid_lt (u a2 a3 M : Nat)
    (hCW : a2+2*a3+4≤2*u) (ha2 : a2≤3) (hM : 2*u≤M) :
    u+a2+a3<M := by omega


/-- Explicit physical two-leaf stars for every high source, avoiding two
arbitrary prescribed exterior sites. The injective pair indexing certifies
all endpoints distinct simultaneously, not just within each star. -/
theorem disjoint_two_leaf_stars {V : Type*} (G : SimpleGraph V) [DecidableEq V]
    [DecidableRel G.Adj] (A B : Finset V) (hdisj : Disjoint A B)
    (N : ↥A→Finset ↥B) (hexact : ∀ (a : ↥A) (b : ↥B),b∈N a↔G.Adj a.val b.val)
    (hdeg : ∀ a,4≤(N a).card)
    (hcap : ∀ S : Finset ↥A,S.Nonempty→excess N S+2≤2*S.card)
    (F : Finset ↥B) (hF : F.card≤2) :
    ∃ g : ↥A × Fin 2 → V,Function.Injective g∧
      ∀ s,g s∈B∧g s∉A∧G.Adj s.1.val (g s)∧
        ∀ b : ↥B,b∈F → g s≠b.val := by
  obtain ⟨f,hf,hm⟩ := graph_neighbor_reserve G A B hdisj N hexact
    (fun a=>by have := hdeg a;omega) hcap (fun _=>0) F (by simpa using hF)
  let q : ↥A→Nat := fun a=>(N a).card-2+0
  let inc : ↥A × Fin 2 → Slot q := fun s=>⟨s.1,⟨s.2.val,by
    have h := hdeg s.1
    have h' := s.2.isLt
    dsimp [q];omega⟩⟩
  have hinj : Function.Injective inc := by
    intro s t he
    have he1 : s.1=t.1 := congrArg Sigma.fst he
    have he2 : s.2.val=t.2.val := congrArg (fun p : Slot q=>p.2.val) he
    exact Prod.ext he1 (Fin.ext he2)
  exact ⟨f∘inc,hf.comp hinj,fun s=>hm (inc s)⟩


/-- No exact cover of all unordered pairs of an even-size nonempty carrier
by pair-disjoint triples. This is the parity obstruction in the u=6
extension of the two-omitted-column argument. -/
theorem even_pair_cover_impossible {V : Type*} [DecidableEq V]
    (A : Finset V) (T : Finset (Finset V))
    (hA : A.Nonempty) (hev : A.card%2=0)
    (hsize : ∀ t∈T,t.card=3) (hsub : ∀ t∈T,t⊆A)
    (huniq : ∀ t∈T,∀ u∈T,t≠u→(t∩u).card≤1)
    (hcover : ∀ a∈A,∀ b∈A,a≠b→∃ t∈T,a∈t∧b∈t) : False := by
  obtain ⟨a,ha⟩ := hA
  let Ta := T.filter (fun t=>a∈t)
  have hunion : Ta.biUnion (fun t=>t.erase a)=A.erase a := by
    ext b
    constructor
    · intro hb
      obtain ⟨t,ht,hb⟩ := mem_biUnion.mp hb
      have ht' := mem_filter.mp ht
      have hb' := mem_erase.mp hb
      exact mem_erase.mpr ⟨hb'.1,hsub t ht'.1 hb'.2⟩
    · intro hb
      obtain ⟨hne,hbA⟩ := mem_erase.mp hb
      obtain ⟨t,ht,hat,hbt⟩ := hcover a ha b hbA hne.symm
      exact mem_biUnion.mpr ⟨t,mem_filter.mpr ⟨ht,hat⟩,mem_erase.mpr ⟨hne,hbt⟩⟩
  have hd : (↑Ta : Set (Finset V)).PairwiseDisjoint (fun t=>t.erase a) := by
    intro t ht u hu hne
    apply disjoint_left.mpr
    intro b hbt hbu
    have ht' := mem_filter.mp ht
    have hu' := mem_filter.mp hu
    have hbt' := mem_erase.mp hbt
    have hbu' := mem_erase.mp hbu
    have htwo : ({a,b}:Finset V)⊆t∩u := by
      intro v hv
      simp only [mem_insert,mem_singleton] at hv
      rcases hv with rfl|rfl
      · exact mem_inter.mpr ⟨ht'.2,hu'.2⟩
      · exact mem_inter.mpr ⟨hbt'.2,hbu'.2⟩
    have hle := card_le_card htwo
    have hc : ({a,b}:Finset V).card=2 := by simp [hbt'.1.symm]
    rw [hc] at hle
    have hlim := huniq t ht'.1 u hu'.1 hne
    omega
  have hsum : (∑ t∈Ta,(t.erase a).card)=2*Ta.card := by
    calc
      _ = ∑ t∈Ta,(2:Nat) := by
        apply sum_congr rfl
        intro t ht
        have ht' := mem_filter.mp ht
        rw [card_erase_of_mem ht'.2,hsize t ht'.1]
      _ = _ := by simp [Nat.mul_comm]
  have hcard := card_biUnion hd
  rw [hunion,hsum,card_erase_of_mem ha] at hcard
  have hpos := card_pos.mpr (show A.Nonempty from ⟨a,ha⟩)
  omega


/-- Three pair-disjoint triples necessarily use at least six sites. -/
theorem three_triples_need_six {V : Type*} [DecidableEq V] (A B C : Finset V)
    (hA : A.card=3) (hB : B.card=3) (hC : C.card=3)
    (hAB : (A∩B).card≤1) (hAC : (A∩C).card≤1) (hBC : (B∩C).card≤1) :
    6≤(A∪B∪C).card := by
  have h1 := card_inter_add_card_union A B
  have h2 := card_inter_add_card_union (A∪B) C
  have hsub : (A∪B)∩C⊆(A∩C)∪(B∩C) := by
    intro x hx
    simp only [mem_union,mem_inter] at hx ⊢
    tauto
  have hc := card_le_card hsub
  have hu := card_union_le (A∩C) (B∩C)
  omega

/-- CW-1 and complete pair coverage on six branches force the impossible
even-carrier triple design (m2=0, m3=5). -/
theorem six_full_cover_count (m2 m3 : Nat)
    (hCW : m2+2*m3≤10) (hcover : m2+3*m3=15) :
    m2=0 ∧ m3=5 := by omega

end Vivian266

