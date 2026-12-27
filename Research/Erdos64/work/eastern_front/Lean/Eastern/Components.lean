import Eastern.Layers

/-! Partition of the degree-at-most-two layer, including isolated vertices. -/
namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type} {G : SimpleGraph V} {S C D : Finset V}

def Shut (G : SimpleGraph V) (S C : Finset V) : Prop :=
  ∀ u ∈ C, ∀ v ∈ S, G.Adj u v → v ∈ C

def pieces (G : SimpleGraph V) (S : Finset V) : Finset (Finset V) :=
  S.powerset.filter fun C => C.Nonempty ∧ Shut G S C ∧ Joined G C

theorem mem_pieces : C ∈ pieces G S ↔
    C ⊆ S ∧ C.Nonempty ∧ Shut G S C ∧ Joined G C := by simp [pieces]

theorem piece_cover {x : V} (hx : x ∈ S) : ∃ C ∈ pieces G S, x ∈ C := by
  let F := S.powerset.filter fun C => x ∈ C ∧ Shut G S C
  have self : S ∈ F := mem_filter.mpr
    ⟨mem_powerset.mpr (Subset.refl _),hx,fun _ _ _ h _ => h⟩
  obtain ⟨C,c,minC⟩ := F.exists_min_image card ⟨_,self⟩
  obtain ⟨sub,xc,closed⟩ := mem_filter.mp c
  have cs := mem_powerset.mp sub
  refine ⟨C,mem_pieces.mpr ⟨cs,⟨_,xc⟩,closed,?_⟩,xc⟩
  intro T tc ne h
  have closeT : Shut G S T :=
    fun i hi j hj e => h i hi j (closed i (tc hi) j hj e) e
  by_cases xt : x ∈ T
  · exact eq_of_subset_of_card_le tc (minC T
      (mem_filter.mpr ⟨mem_powerset.mpr (tc.trans cs),xt,closeT⟩))
  have rest : C \ T ∈ F := by
    refine mem_filter.mpr ⟨mem_powerset.mpr (sdiff_subset.trans cs),
      mem_sdiff.mpr ⟨xc,xt⟩,?_⟩
    intro i hi j hj e
    obtain ⟨ic,it⟩ := mem_sdiff.mp hi
    exact mem_sdiff.mpr ⟨closed i ic j hj e,fun jt => it (closeT j jt i (cs ic) e.symm)⟩
  exact False.elim ((not_lt_of_ge (minC _ rest)) (card_lt_card (sdiff_ssubset tc ne)))

theorem piece_same (c : C ∈ pieces G S) (d : D ∈ pieces G S) {x : V}
    (xc : x ∈ C) (xd : x ∈ D) : C = D := by
  obtain ⟨cs,_,cc,cj⟩ := mem_pieces.mp c
  obtain ⟨ds,_,dc,dj⟩ := mem_pieces.mp d
  have n : (C ∩ D).Nonempty := ⟨x,mem_inter.mpr ⟨xc,xd⟩⟩
  have a : C ∩ D = C := cj _ inter_subset_left n fun i hi j hj e =>
    mem_inter.mpr ⟨hj,dc i (mem_inter.mp hi).2 j (cs hj) e⟩
  have b : C ∩ D = D := dj _ inter_subset_right n fun i hi j hj e =>
    mem_inter.mpr ⟨cc i (mem_inter.mp hi).1 j (ds hj) e,hj⟩
  exact a.symm.trans b

theorem piece_disjoint (c : C ∈ pieces G S) (d : D ∈ pieces G S) (ne : C ≠ D) :
    Disjoint C D := disjoint_left.mpr fun _ xc xd => ne (piece_same c d xc xd)

theorem pieces_sep (G : SimpleGraph V) (S : Finset V) :
    (↑(pieces G S) : Set (Finset V)).PairwiseDisjoint id :=
  fun _ c _ d ne => piece_disjoint c d ne

theorem pieces_full (G : SimpleGraph V) (S : Finset V) :
    (pieces G S).biUnion id = S := by
  ext x
  exact mem_biUnion.trans ⟨fun ⟨_,c,h⟩ => (mem_pieces.mp c).1 h,fun hx => piece_cover hx⟩

theorem piece_sum (G : SimpleGraph V) (S : Finset V) (f : V → ℕ) :
    ∑ C ∈ pieces G S, ∑ v ∈ C, f v = ∑ v ∈ S, f v := by
  simpa only [id, pieces_full] using (sum_biUnion (f:=f) (pieces_sep G S)).symm

theorem piece_cards (G : SimpleGraph V) (S : Finset V) :
    ∑ C ∈ pieces G S, C.card = S.card := by
  have h := (card_biUnion (pieces_sep G S)).symm
  rw [pieces_full] at h
  exact h

theorem piece_filter (G : SimpleGraph V) (S : Finset V) (p : V → Prop) [DecidablePred p] :
    ∑ C ∈ pieces G S, (C.filter p).card = (S.filter p).card := by
  simp_rw [card_filter]
  exact piece_sum G S _

variable [Fintype V]

def touches (G : SimpleGraph V) (C : Finset V) : Prop :=
  ∃ u ∈ C, ∃ z ∈ zero G, G.Adj u z

def jobs (G : SimpleGraph V) : Finset (Finset V) :=
  (pieces G (layer G)).filter (fun C => C.card % 3 ≠ 0 ∧ ¬touches G C)

def spare (G : SimpleGraph V) : Finset (Finset V) :=
  (pieces G (layer G)).filter (fun C => C.card % 3 ≠ 0 ∧ touches G C)

theorem mem_jobs : C ∈ jobs G ↔
    C ∈ pieces G (layer G) ∧ C.card % 3 ≠ 0 ∧ ¬ touches G C := mem_filter

theorem mem_spare : C ∈ spare G ↔
    C ∈ pieces G (layer G) ∧ C.card % 3 ≠ 0 ∧ touches G C := mem_filter

theorem jobs_sub (G : SimpleGraph V) : jobs G ⊆ pieces G (layer G) := filter_subset _ _
theorem spare_sub (G : SimpleGraph V) : spare G ⊆ pieces G (layer G) := filter_subset _ _
theorem jobs_spare (G : SimpleGraph V) : Disjoint (jobs G) (spare G) :=
  disjoint_left.mpr fun _ j t => (mem_jobs.mp j).2.2 (mem_spare.mp t).2.2

/-- A positive remainder component away from the zero layer is an entire
    component of the low vertices. The residual degree obstruction is high. -/
theorem Least.witness (g : Least G) (j : C ∈ jobs G) :
    ∃ w ∈ high G, cnt G (univ \ C) w ≤ 2 := by
  obtain ⟨c,_,nt⟩ := mem_jobs.mp j
  obtain ⟨cs,nc,cl,_⟩ := mem_pieces.mp c
  obtain ⟨x,hx⟩ := nc
  obtain ⟨v,hv,_⟩ := cnt_pos.mp (mem_layer.mp (cs hx)).2
  have n : (univ \ C).Nonempty :=
    ⟨v, mem_sdiff.mpr ⟨mem_univ _,fun vc => disjoint_left.mp (sepHL G) hv (layer_low G (cs vc))⟩⟩
  have lt := card_lt_card (sdiff_ssubset (subset_univ C) ⟨_,hx⟩)
  rw [card_univ] at lt
  obtain ⟨w,hw,small⟩ := g.small G g.clean _ n lt
  refine ⟨w,?_,small⟩
  by_contra nh
  have wl : w ∈ low G := mem_sdiff.mpr ⟨mem_univ _,nh⟩
  have no : cnt G C w = 0 := by
    apply cnt_zero
    intro u hu e
    by_cases wz : w ∈ zero G
    · exact nt ⟨u,hu,w,wz,e.symm⟩
    exact (mem_sdiff.mp hw).2 (cl u hu w (mem_sdiff.mpr ⟨wl,wz⟩) e.symm)
  have split := cnt_sdiff G (subset_univ C) w
  have := g.degree w
  omega

end
end Eastern
