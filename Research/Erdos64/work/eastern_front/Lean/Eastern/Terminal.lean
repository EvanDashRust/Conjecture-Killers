import Eastern.Density

/-! At least two high terminals survive erasure of the double witnesses as
    soon as the original graph has two. This gives finite-order improvements
    to both projections in Alice's argument. -/
namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section
variable {V : Type} [Fintype V] {G : SimpleGraph V} {f : Finset V → V}
  {x y z w : V} {C : Finset V}

theorem Least.common (g : Least G) (hne : x ≠ z)
    (xy : G.Adj x y) (yz : G.Adj y z) (xw : G.Adj x w) (wz : G.Adj w z) : y=w := by
  by_contra ne
  let p : G.Walk x x := .cons xy (.cons yz (.cons wz.symm (.cons xw.symm .nil)))
  have cy : p.IsCycle := by
    apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
    constructor
    · rw [Walk.isPath_def]
      simp [p,Walk.tail_cons,ne,hne.symm,xy.ne.symm,yz.ne,xw.ne.symm,wz.ne.symm]
    · simp [p]
  exact g.clean ⟨2,by decide,x,p,cy,by simp [p]⟩

theorem Least.job_degree (g : Least G) (j : C ∈ jobs G) (hx : x ∈ C) :
    cnt G C x + cnt G (high G) x = 3 := by
  obtain ⟨p,_,nt⟩ := mem_jobs.mp j
  obtain ⟨sub,_,shut,_⟩ := mem_pieces.mp p
  have eq : C.filter (G.Adj x) = (layer G).filter (G.Adj x) := by
    refine Subset.antisymm (filter_subset_filter _ sub) ?_
    intro u hu
    obtain ⟨l,e⟩ := mem_filter.mp hu
    exact mem_filter.mpr ⟨shut x hx u l e,e⟩
  have z : cnt G (zero G) x = 0 := cnt_zero fun u hu e => nt ⟨x,hx,u,hu,e⟩
  have := g.layer_count (sub hx)
  rw [z,add_zero] at this
  simpa [cnt,eq] using this

theorem Assignment.twin_high (hf : Assignment G f) (tc : C ∈ twins G f)
    (hx : x ∈ C) (hy : y ∈ high G) (e : G.Adj x y) :
    y ∈ insert (f C) (rest G f) := by
  by_cases d : y ∈ doubles G f
  · exact mem_insert.mpr (.inl (hf.localize (twins_sub G f tc) hx d e).2.symm)
  · exact mem_insert.mpr (.inr (mem_sdiff.mpr ⟨hy,d⟩))


theorem Assignment.twin_terminals (hf : Assignment G f) (g : Least G)
    (tc : C ∈ twins G f) : 2 ≤ (rest G f).card := by
  by_contra! small
  have j := (mem_twins.mp tc).1
  have fc := (hf C j).1
  have sub := (mem_pieces.mp (jobs_sub G j)).1
  have away {u v : V} (hu : u ∈ C) (hv : v ∈ high G) : u ≠ v :=
    fun eq => disjoint_left.mp (sepHL G) hv (eq ▸ layer_low G (sub hu))
  have contact {u : V} (hu : u ∈ C) : 0 < cnt G (high G) u :=
    (mem_layer.mp (sub hu)).2
  -- A site with two contacts sees every available high.
  have all {u v : V} (hu : u ∈ C) (two : 2 ≤ cnt G (high G) u)
      (hv : v ∈ insert (f C) (rest G f)) : G.Adj u v := by
    have cap := card_insert_le (f C) (rest G f)
    have eq : (high G).filter (G.Adj u) = insert (f C) (rest G f) := by
      apply eq_of_subset_of_card_le
      · intro b hb
        exact hf.twin_high tc hu (mem_filter.mp hb).1 (mem_filter.mp hb).2
      · unfold cnt at two
        omega
    rw [←eq] at hv
    exact (mem_filter.mp hv).2
  have degree {u : V} (hu : u ∈ C) : cnt G C u = 2 := by
    have eq := g.job_degree j hu
    have pos := contact hu
    have cap := g.high_cap (layer_low G (sub hu))
    by_contra bad
    have two : 2 ≤ cnt G (high G) u := by omega
    obtain ⟨v,hv,uv⟩ := cnt_pos.mp (show 0<cnt G C u by omega)
    by_cases more : 1<cnt G C v
    · obtain ⟨r,hr,ru⟩ := exists_mem_ne more u
      obtain ⟨rc,vr⟩ := mem_filter.mp hr
      obtain ⟨b,hb,rb⟩ := cnt_pos.mp (contact rc)
      have ub := all hu two (hf.twin_high tc rc hb rb)
      exact away hv hb (g.common ru vr.symm uv.symm rb ub.symm)
    · have eq' := g.job_degree j hv
      have two' : 2 ≤ cnt G (high G) v := by omega
      obtain ⟨a,ha,b,hb,ab⟩ := one_lt_card.mp two
      obtain ⟨ah,ua⟩ := mem_filter.mp ha
      obtain ⟨bh,ub⟩ := mem_filter.mp hb
      have va := all hv two' (hf.twin_high tc hu ah ua)
      have vb := all hv two' (hf.twin_high tc hu bh ub)
      exact ab (g.common uv.ne ua va.symm ub vb.symm)
  -- Every middle sees one of the owner's two contacts.
  obtain ⟨a,b,ab,E⟩ := card_eq_two.mp (hf.twin_count tc)
  have member (v : V) : v ∈ C ∧ G.Adj (f C) v ↔ v=a ∨ v=b := by
    rw [← mem_filter,E]
    simp
  obtain ⟨ac,fa⟩ := (member a).mpr (.inl rfl)
  obtain ⟨bc,fb⟩ := (member b).mpr (.inr rfl)
  have cover {u : V} (hu : u ∈ C) : G.Adj u a ∨ G.Adj u b := by
    by_contra! missing
    have other {v : V} (vc : v ∈ C) (uv : G.Adj u v) :
        ∃ h ∈ rest G f, G.Adj v h := by
      obtain ⟨h,hh,vh⟩ := cnt_pos.mp (contact vc)
      rcases mem_insert.mp (hf.twin_high tc vc hh vh) with he|r
      · rw [he] at vh
        rcases (member v).mp ⟨vc,vh.symm⟩ with rfl|rfl
        · exact (missing.1 uv).elim
        · exact (missing.2 uv).elim
      · exact ⟨_,r,vh⟩
    obtain ⟨p,hp,q,hq,pq⟩ := one_lt_card.mp (show 1<cnt G C u by rw [degree hu]; decide)
    obtain ⟨pc,up⟩ := mem_filter.mp hp
    obtain ⟨qc,uq⟩ := mem_filter.mp hq
    obtain ⟨s,hs,ps⟩ := other pc up
    obtain ⟨t,ht,qt⟩ := other qc uq
    have st := card_le_one.mp (Nat.le_of_lt_succ small) s hs t ht
    rw [← st] at qt
    exact away hu (rest_sub G f hs) (g.common pq up.symm uq ps qt.symm)
  have edge := (cover ac).resolve_left (fun e => e.ne rfl)
  obtain ⟨u,hu,ub⟩ := exists_mem_ne (show 1<cnt G C a by rw [degree ac]; decide) b
  obtain ⟨uc,au⟩ := mem_filter.mp hu
  obtain ⟨z,hz,za⟩ := exists_mem_ne (show 1<cnt G C u by rw [degree uc]; decide) a
  obtain ⟨zc,uz⟩ := mem_filter.mp hz
  have zb : z ≠ b := fun eq => away uc fc (g.common ab au (eq ▸ uz) fa.symm fb)
  have last : G.Adj z b := by
    refine (cover zc).resolve_left ?_
    intro az
    have eq : ({b,u} : Finset V) = C.filter (G.Adj a) := by
      apply eq_of_subset_of_card_le
      · intro v hv
        simp only [mem_insert,mem_singleton] at hv
        rcases hv with rfl|rfl
        · exact mem_filter.mpr ⟨bc,edge⟩
        · exact mem_filter.mpr ⟨uc,au⟩
      · rw [card_pair ub.symm]
        exact le_of_eq (degree ac)
    have hm : z ∈ ({b,u} : Finset V) := by rw [eq]; exact mem_filter.mpr ⟨zc,az.symm⟩
    simp [zb,uz.ne.symm] at hm
  exact ub (g.common za.symm au uz edge last.symm)

theorem Assignment.surviving (hf : Assignment G f) (g : Least G) (hh : 2 ≤ (high G).card) :
    2 ≤ (rest G f).card := by
  by_cases haveDouble : (doubles G f).Nonempty
  · obtain ⟨v,hv⟩ := haveDouble
    obtain ⟨A,ha,_⟩ := hf.twoPieces hv
    obtain ⟨aj,eq⟩ := mem_owned.mp ha
    exact hf.twin_terminals g (mem_twins.mpr ⟨aj,eq.symm ▸ hv⟩)
  · simpa [rest,not_nonempty_iff_eq_empty.mp haveDouble] using hh


/-- A full accounting proof with the nine units saved after deleting
    the double witnesses. -/
theorem Least.alice_finite (g : Least G) (hh : 2 ≤ (high G).card) :
    9*G.edgeFinset.card + 23 ≤ 17*Fintype.card V := by
  obtain ⟨f,hf⟩ := g.assign
  obtain ⟨P⟩ := hf.base g
  obtain ⟨Q⟩ := P.choose_extra g
  have h₂ := g.two_high_sharp
  have h₄ := g.four_high_sharp (Q.pack g)
  obtain ⟨x,ex⟩ := Nat.exists_eq_add_of_le g.two_high
  obtain ⟨y,ey⟩ := Nat.exists_eq_add_of_le (g.four_high (Q.pack g))
  have r₂ := g.two_after_sharp f
  have r₄ := g.four_after_sharp f (Q.pack g)
  rw [terminalSaving_of_two hh] at h₂ h₄
  rw [terminalSaving_of_two (hf.surviving g hh)] at r₂ r₄
  have count : (rest G f).card + (doubles G f).card = (high G).card :=
    card_sdiff_add_card_eq_card (doubles_sub G f)
  have deg : 2*G.edgeFinset.card+2*(high G).card+(zero G).card+x =
      4*Fintype.card V := by
    have := g.degree_count
    omega
  have := Q.losses hf
  exact finiteSaving deg ey.symm (Q.order g) hf.jobs_bound (by omega) (by omega) (by omega)

/-- Alice's inequality with a finite-order saving when there are at least two highs. -/
theorem Standard.alice_finite (g : Standard G) (hh : 2 ≤ (high G).card) :
    9*G.edgeFinset.card + 23 ≤ 17*Fintype.card V :=
  g.toLeast.alice_finite hh


/-- In a square-free minimum-degree-three graph the length-two neighbors
    through distinct middles are all different. -/
theorem Least.degree_cap (g : Least G) (v : V) :
    2*cnt G univ v + 1 ≤ Fintype.card V := by
  let A := univ.filter (G.Adj v)
  let S := (univ : Finset V).erase v
  have cap {w : V} (hw : w ∈ S) : cnt G A w ≤ 1 := by
    apply card_le_one.mpr
    intro y hy z hz
    obtain ⟨yA,wy⟩ := mem_filter.mp hy
    obtain ⟨zA,wz⟩ := mem_filter.mp hz
    exact g.common (mem_erase.mp hw).1 wy (mem_filter.mp yA).2.symm wz (mem_filter.mp zA).2.symm
  have bound : (∑ w ∈ S, cnt G A w) ≤ S.card :=
    (sum_le_sum (fun i hi => cap hi)).trans (by simp)
  rw [cnt_swap] at bound
  have lo {w : V} (_hw : w ∈ A) : 2 ≤ cnt G S w := by
    have rem := cnt_sdiff G (subset_univ {v}) w
    rw [sdiff_singleton_eq_erase] at rem
    change cnt G S w + _ = _ at rem
    have one := cnt_le G {v} w
    rw [card_singleton] at one
    have := g.degree w
    omega
  have size : 2*cnt G univ v ≤ S.card := by
    calc
      2*cnt G univ v = ∑ _ ∈ A, (2:ℕ) := by simp [A,cnt,Nat.mul_comm]
      _ ≤ ∑ w ∈ A, cnt G S w := sum_le_sum (fun i hi => lo hi)
      _ ≤ _ := bound
  have count : S.card+1=Fintype.card V := by
    rw [←card_univ]
    exact card_erase_add_one (mem_univ v)
  omega

/-- Degree sum split into high and cubic degrees. -/
theorem Least.sum_high (g : Least G) :
    (∑ v ∈ high G, cnt G univ v)+3*(low G).card = 2*G.edgeFinset.card := by
  have lowSum : ∑ v ∈ low G, cnt G univ v = 3*(low G).card :=
    (sum_congr rfl fun _ h => g.cubic h).trans (by simp [Nat.mul_comm])
  have full : ∑ v, cnt G univ v = 2*G.edgeFinset.card := by
    simp_rw [cnt_full]
    exact G.sum_degrees_eq_twice_card_edges
  have split := sum_sdiff (f:=cnt G univ) (subset_univ (high G))
  change (∑ v ∈ low G, cnt G univ v) + _ = _ at split
  omega

theorem Least.small_high (g : Least G) (hh : (high G).card≤1) :
    9*G.edgeFinset.card+23 ≤ 17*Fintype.card V := by
  have full := g.sum_high
  have split : (low G).card+(high G).card=Fintype.card V := by
    rw [←card_univ]
    exact card_sdiff_add_card_eq_card (subset_univ (high G))
  by_cases pos : (high G).Nonempty
  · obtain ⟨u,hu⟩ := pos
    have eq : high G = {u} :=
      (eq_of_subset_of_card_le (singleton_subset_iff.mpr hu) (by simpa using hh)).symm
    rw [eq,card_singleton] at split
    rw [eq,sum_singleton] at full
    have := g.degree_cap u
    have := mem_high.mp hu
    omega
  · obtain ⟨v⟩ := g.pos
    rw [not_nonempty_iff_eq_empty.mp pos,sum_empty] at full
    have := g.degree_cap v
    have := g.degree v
    omega

/-- The same additive saving now holds with no restriction on the high set. -/
theorem Standard.alice_strong (g : Standard G) :
    9*G.edgeFinset.card+23 ≤ 17*Fintype.card V := by
  by_cases h : 2≤(high G).card
  · exact g.alice_finite h
  · exact g.toLeast.small_high (by omega)

/-- A band for the total excess. The upper bound uses the square-free
    degree cap and the actual number of high vertices. -/
theorem Standard.edge_band (g : Standard G) :
    3*Fintype.card V + (high G).card ≤ 2*G.edgeFinset.card ∧
    4*G.edgeFinset.card + 7*(high G).card ≤
      6*Fintype.card V + (high G).card*Fintype.card V ∧
    9*G.edgeFinset.card + 23 ≤ 17*Fintype.card V := by
  have split : (low G).card+(high G).card=Fintype.card V := by
    rw [←card_univ]
    exact card_sdiff_add_card_eq_card (subset_univ (high G))
  have full := g.toLeast.sum_high
  have bottom : 4*(high G).card ≤ ∑ v ∈ high G, cnt G univ v := by
    simpa [Nat.mul_comm] using sum_le_sum (s:=high G) (f:=fun _ => 4)
      (g:=cnt G univ) (fun _ hv => mem_high.mp hv)
  have top : 2*(∑ v ∈ high G, cnt G univ v)+(high G).card ≤
      (high G).card*Fintype.card V := by
    have hh := sum_le_sum (s:=high G) (f:=fun v => 2*cnt G univ v + 1)
      (g:=fun _ => Fintype.card V) (fun v _ => g.toLeast.degree_cap v)
    simpa [sum_add_distrib,← mul_sum] using hh
  exact ⟨by omega,by omega,g.alice_strong⟩

end
end Eastern
