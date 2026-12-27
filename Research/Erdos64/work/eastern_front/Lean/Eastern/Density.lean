import Eastern.Reserve
import Eastern.Routes
import Eastern.Standard

/-!
The full 17/9 inequality. From a standard least unrestricted counterexample,
construct and count Alice's protected triples and the separate projections,
first on all high vertices and then off the double witnesses.
-/
namespace Eastern
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V : Type} [Fintype V] {G : SimpleGraph V} {f : Finset V → V}
  {T : Finset (Triple V)}

theorem Packed.low (pt : Packed G (layer G) (low G) T) : Packed G (low G) (low G) T := by
  refine ⟨?_,pt.2⟩
  intro t ht
  obtain ⟨l,r,s,e,a,h⟩ := pt.1 _ ht
  exact ⟨layer_low G l,layer_low G r,s,e,a,h⟩

omit [Fintype V] in
theorem Packed.sub {D C : Finset V} (pt : Packed G D C T) {U : Finset (Triple V)}
    (inc : U ⊆ T) : Packed G D C U :=
  ⟨fun t ht => pt.1 t (inc ht),fun t ht u hu => pt.2 t (inc ht) u (inc hu)⟩

theorem Least.two_high_sharp (g : Least G) : (both G).card + terminalSaving (high G).card ≤ 2*(high G).card :=
  twoBudgetSharp g _ _ g.high_lt
    (Disjoint.mono_right ((both_layer G).trans (layer_low G)) (sepHL G))
    (fun _ x => (mem_both.mp x).2)

theorem Least.two_high (g : Least G) : (both G).card ≤ 2*(high G).card :=
  (Nat.le_add_right _ _).trans (g.two_high_sharp)

theorem Least.four_high_sharp (g : Least G) (pt : Packed G (layer G) (low G) T) :
    T.card + terminalSaving (high G).card ≤ 2*(high G).card := by
  apply fourBudgetSharp g _ _ _ g.high_lt (sepHL G) pt.low
  intro t ht
  obtain ⟨hl,hr,_⟩ := pt.1 _ ht
  exact ⟨(mem_layer.mp hl).2,(mem_layer.mp hr).2⟩

theorem Least.four_high (g : Least G) (pt : Packed G (layer G) (low G) T) :
    T.card ≤ 2*(high G).card :=
  (Nat.le_add_right _ _).trans (g.four_high_sharp pt)

theorem Least.two_after_sharp (g : Least G) (f : Finset V → V) :
    (both G).card + terminalSaving (rest G f).card ≤ 2*(rest G f).card + ((layer G).filter (lost G f)).card := by
  let retained := (both G).filter (fun x => ¬lost G f x)
  have sep := Disjoint.mono (rest_sub G f)
    ((filter_subset (fun x => ¬lost G f x) (both G)).trans
      ((both_layer G).trans (layer_low G))) (sepHL G)
  have lt := (card_le_card (rest_sub G f)).trans_lt g.high_lt
  have two : retained.card + terminalSaving (rest G f).card ≤ 2*(rest G f).card := by
    apply twoBudgetSharp g _ _ lt sep
    intro v hv
    obtain ⟨vb,h⟩ := mem_filter.mp hv
    exact Nat.le_of_not_lt (fun hn => h ⟨vb,hn⟩)
  have upper : ((both G).filter (lost G f)).card ≤ ((layer G).filter (lost G f)).card :=
    card_le_card (filter_subset_filter _ (both_layer G))
  have eq := card_filter_add_card_filter_not (s := both G) (lost G f)
  unfold retained at two
  omega

theorem Least.two_after (g : Least G) (f : Finset V → V) :
    (both G).card ≤ 2*(rest G f).card + ((layer G).filter (lost G f)).card :=
  (Nat.le_add_right _ _).trans (g.two_after_sharp f)

theorem Least.four_after_sharp (g : Least G) (f : Finset V → V)
    (pt : Packed G (layer G) (low G) T) :
    T.card + terminalSaving (rest G f).card ≤ 2*(rest G f).card + (T.filter (bad G f)).card := by
  let retained := T.filter (fun t => ¬bad G f t)
  have sep := Disjoint.mono_left (rest_sub G f) (sepHL G)
  have lt := (card_le_card (rest_sub G f)).trans_lt g.high_lt
  have four : retained.card + terminalSaving (rest G f).card ≤ 2*(rest G f).card := by
    apply fourBudgetSharp g _ _ _ lt sep (pt.low.sub (filter_subset _ _))
    intro t ht
    have keep := (mem_filter.mp ht).2
    exact ⟨Nat.pos_of_ne_zero (fun b => keep (.inl b)),
      Nat.pos_of_ne_zero (fun b => keep (.inr b))⟩
  have eq := card_filter_add_card_filter_not (s := T) (bad G f)
  unfold retained at four
  omega

theorem Least.four_after (g : Least G) (f : Finset V → V)
    (pt : Packed G (layer G) (low G) T) :
    T.card ≤ 2*(rest G f).card + (T.filter (bad G f)).card :=
  (Nat.le_add_right _ _).trans (g.four_after_sharp f pt)


/-- All sites in the second projection can be retained except the blocked
    triples. The two-erasure bound uses the very same witness assignment. -/
theorem Base.Chosen.weighted (g : Least G) (hf : Assignment G f) {P : Base G f}
    (Q : P.Chosen) :
    (both G).card + 2*Q.full.card ≤
      6*((high G).card - (doubles G f).card) + 4*(doubles G f).card := by
  have count : (rest G f).card = (high G).card - (doubles G f).card :=
    card_sdiff_of_subset (doubles_sub G f)
  have := g.two_after f
  have := g.four_after f (Q.pack g)
  have := Q.losses hf
  omega

/-- A precise graph-level version, keeping both slacks and the zero layer. -/
theorem Least.alice_data (g : Least G) :
    ∃ (f : Finset V → V) (T : Finset (Triple V)) (x y : ℕ),
      Assignment G f ∧ Packed G (layer G) (low G) T ∧
      (both G).card + x = 2*(high G).card ∧ T.card + y = 2*(high G).card ∧
      2*(doubles G f).card ≤ x+2*y ∧
      Fintype.card V ≤ (high G).card+4*(zero G).card+3*T.card+2*(jobs G).card ∧
      18*G.edgeFinset.card+(zero G).card+7*x+2*y ≤ 34*Fintype.card V := by
  obtain ⟨f,hf⟩ := g.assign
  obtain ⟨P⟩ := hf.base g
  obtain ⟨Q⟩ := P.choose_extra g
  obtain ⟨x,ex⟩ := Nat.exists_eq_add_of_le g.two_high
  obtain ⟨y,ey⟩ := Nat.exists_eq_add_of_le (g.four_high (Q.pack g))
  have budget := doubleBudget ex.symm ey.symm
    (card_le_card (doubles_sub G f)) (Q.weighted g hf)
  have deg : 2*G.edgeFinset.card+2*(high G).card+(zero G).card+x =
      4*Fintype.card V := by
    have := g.degree_count
    omega
  exact ⟨f,Q.full,x,y,hf,Q.pack g,ex.symm,ey.symm,budget,Q.order g,
    aliceBound deg ey.symm (Q.order g) hf.jobs_bound budget⟩

/-- Alice's proposed bound, proved under the standard lexicographic comparison.
    No size, degree cap or restricted comparison assumption is needed. -/
theorem Standard.alice (g : Standard G) :
    9*G.edgeFinset.card ≤ 17*Fintype.card V := by
  obtain ⟨_,_,_,_,_,_,_,_,_,_,ineq⟩ := g.toLeast.alice_data
  omega

/-- If any counterexample exists then one achieving the standard minimum
    satisfies the bound. The statement does not posit such existence. -/
theorem Counterexample.minimum_with_bound (h : Counterexample G) :
    ∃ (U : Type) (_ : Fintype U) (K : SimpleGraph U),
      Standard K ∧ 9*K.edgeFinset.card ≤ 17*Fintype.card U := by
  obtain ⟨U,i,K,hK⟩ := Standard.exists_of_counterexample h
  exact ⟨U,i,K,hK,hK.alice⟩

end
end Eastern
