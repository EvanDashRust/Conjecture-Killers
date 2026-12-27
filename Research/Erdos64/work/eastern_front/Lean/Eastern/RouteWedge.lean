import Eastern.Minimum
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
/-!
The wedge definitions, cycle argument, degree calculations and cardinality
through `wedge_card` are adapted directly from Vivian's Pass 263
(Vivian_Campaign_2026-12-25/Lean263/VivianWedge263.lean). Below we
connect this construction to Eastern.Least, with padded comparison graphs,
and exclude an exceptional terminal of arbitrary positive degree.
-/

namespace Eastern.RouteWedge
open Finset SimpleGraph
open scoped Classical
variable {V : Type*}

abbrev WedgeV (q : V) := Option (Bool × {v : V // v≠q})

def wedgeProj (q : V) : WedgeV q→V
  | none => q
  | some p => p.2.val

def wedgeSide (q : V) : WedgeV q→Option Bool
  | none => none
  | some p => some p.1

def wedge (G : SimpleGraph V) (q : V) : SimpleGraph (WedgeV q) where
  Adj x y := G.Adj (wedgeProj q x) (wedgeProj q y) ∧
    (x=none∨y=none∨wedgeSide q x=wedgeSide q y)
  symm := ⟨fun x y ⟨h,h'⟩=>⟨h.symm,by rcases h' with h'|h'|h' <;> tauto⟩⟩
  loopless := ⟨fun _ h=>G.loopless.irrefl _ h.1⟩

def wedgeHom (G : SimpleGraph V) (q : V) : wedge G q→g G :=
  ⟨wedgeProj q,fun h=>h.1⟩

theorem wedge_proj_none_iff (q : V) (v : WedgeV q) : wedgeProj q v=q↔v=none := by
  cases v with
  | none => simp [wedgeProj]
  | some p => simp [wedgeProj,p.2.property]

theorem wedge_eq_of_proj_side (q : V) {x y : WedgeV q}
    (hp : wedgeProj q x=wedgeProj q y) (hs : wedgeSide q x=wedgeSide q y) : x=y := by
  cases x with
  | none =>
    exact (wedge_proj_none_iff q y).mp hp.symm |>.symm
  | some a =>
    cases y with
    | none => exact (wedge_proj_none_iff q (some a)).mp hp
    | some b =>
      congr 1
      exact Prod.ext (Option.some.inj hs) (Subtype.ext hp)

/-- Along a walk avoiding the common apex, every vertex belongs to
the same physical copy. -/
theorem wedge_walk_same_side (G : SimpleGraph V) (q : V) {x y : WedgeV q}
    (p : (wedge G q).Walk x y) (h : none∉p.support) :
    ∀v∈p.support,wedgeSide q v=wedgeSide q x := by
  induction p with
  | nil => intro v hv; simp at hv; subst v; rfl
  | @cons a b c e p ih =>
    intro v hv
    have ha : a≠none := by intro ha;apply h;simp [ha]
    have hb : b≠none := by intro hb;apply h;exact List.mem_cons_of_mem _ (hb ▸ p.start_mem_support)
    have hp : none∉p.support := fun hn=>h (by simp [hn])
    have hab : wedgeSide q a=wedgeSide q b := e.2.resolve_left ha |>.resolve_left hb
    simp only [Walk.support_cons,List.mem_cons] at hv
    rcases hv with rfl|hv
    · rfl
    · exact (ih hp v hv).trans hab.symm

/-- A walk ending at the apex with no repeated vertices has every
non-apex support vertex on the same side. -/
theorem wedge_path_to_apex (G : SimpleGraph V) (q : V) {x y : WedgeV q}
    (p : (wedge G q).Walk x y) (hy : y=none) (hp : p.IsPath) :
    ∀v∈p.support,v≠none→wedgeSide q v=wedgeSide q x := by
  induction p with
  | nil => intro v hv hvn; simp at hv; exact False.elim (hvn (hv.trans hy))
  | @cons a b c e p ih =>
    intro v hv hvn
    have ha : a≠none := by
      intro ha
      have hpath:=hp.support_nodup
      simp only [Walk.support_cons,List.nodup_cons] at hpath
      exact hpath.1 ((hy.trans ha.symm) ▸ p.end_mem_support)
    simp only [Walk.support_cons,List.mem_cons] at hv
    rcases hv with rfl|hv
    · rfl
    · have hb : b≠none := by
        intro hb
        have hnil := hp.of_cons.nil_iff_eq.mpr (hb.trans hy.symm)
        have hvb := (p.nil_iff_support_eq.mp hnil)
        rw [hvb] at hv
        simp at hv
        exact hvn (hv.trans hb)
      have hab : wedgeSide q a=wedgeSide q b := e.2.resolve_left ha |>.resolve_left hb
      exact (ih hy hp.of_cons v hv hvn).trans hab.symm

/-- Any simple cycle through the common apex maps to a simple
cycle of exactly the same length in the original copy. -/
theorem wedge_cycle_at_apex (G : SimpleGraph V) (q : V)
    (p : (wedge G q).Walk none none) (hc : p.IsCycle) :
    (p.map (wedgeHom G q)).IsCycle := by
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_,by rw [Walk.length_map]; exact hc.three_le_length⟩
  rw [Walk.isPath_def,Walk.support_tail_of_not_nil _]
  · rw [Walk.support_map,← List.map_tail]
    apply List.Nodup.map_on _ hc.support_nodup
    intro a ha b hb he
    change wedgeProj q a=wedgeProj q b at he
    by_cases ha0 : a=none
    · subst a
      exact (wedge_proj_none_iff q b).mp he.symm |>.symm
    · have hb0 : b≠none := by
        intro h;subst b;exact ha0 ((wedge_proj_none_iff q a).mp he)
      have ha' : a∈p.tail.support := by simpa only [p.support_tail_of_not_nil hc.not_nil] using ha
      have hb' : b∈p.tail.support := by simpa only [p.support_tail_of_not_nil hc.not_nil] using hb
      have h1 := wedge_path_to_apex G q p.tail rfl hc.isPath_tail a ha' ha0
      have h2 := wedge_path_to_apex G q p.tail rfl hc.isPath_tail b hb' hb0
      exact wedge_eq_of_proj_side q he (h1.trans h2.symm)
  · intro hn
    have hz := Walk.length_eq_zero_iff.mpr hn
    rw [Walk.length_map] at hz
    have := hc.three_le_length
    omega

/-- A simple cycle in the wedge cannot mix copies. If necessary rotate
to the shared apex before projecting. -/
theorem wedge_cycle (G : SimpleGraph V) (q : V) {v : WedgeV q}
    (p : (wedge G q).Walk v v) (hc : p.IsCycle) :
    ∃v' : V,∃p' : G.Walk v' v',p'.IsCycle∧p'.length=p.length := by
  classical
  by_cases h : none∈p.support
  · let c := p.rotate none h
    have hcyc := hc.rotate h
    exact ⟨(wedgeHom G q) none,c.map (wedgeHom G q),wedge_cycle_at_apex G q c hcyc,by rw [Walk.length_map]; simp [c]⟩
  · have hs := wedge_walk_same_side G q p h
    refine ⟨(wedgeHom G q) v,p.map (wedgeHom G q),?_,Walk.length_map _ _⟩
    apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
    refine ⟨?_,by rw [Walk.length_map]; exact hc.three_le_length⟩
    rw [Walk.isPath_def,Walk.support_tail_of_not_nil _]
    · rw [Walk.support_map,← List.map_tail]
      apply List.Nodup.map_on _ hc.support_nodup
      intro a ha b hb he
      apply wedge_eq_of_proj_side q he
      exact (hs a (List.mem_of_mem_tail ha)).trans (hs b (List.mem_of_mem_tail hb)).symm
    · intro hn
      have hz := Walk.length_eq_zero_iff.mpr hn
      rw [Walk.length_map] at hz
      have := hc.three_le_length
      omega


end Eastern.RouteWedge

namespace Eastern.RouteWedge
open Finset SimpleGraph
open scoped Classical
variable {V : Type*} [DecidableEq V]

def sideMap (q : V) (s : Bool) (v : V) : WedgeV q :=
  if h:v=q then none else some (s,⟨v,h⟩)

@[simp] theorem sideMap_proj (q : V) (s : Bool) (v : V) :
    wedgeProj q (sideMap q s v)=v := by
  by_cases h:v=q <;> simp [sideMap,h,wedgeProj]

def sideEmb (q : V) (s : Bool) : V ↪ WedgeV q where
  toFun := sideMap q s
  inj' := by
    intro a b h
    change sideMap q s a=sideMap q s b at h
    exact (sideMap_proj q s a).symm.trans ((congrArg (wedgeProj q) h).trans (sideMap_proj q s b))

@[simp] theorem sideEmb_proj (q : V) (s : Bool) (v : V) :
    wedgeProj q (sideEmb q s v)=v := sideMap_proj q s v

theorem sideEmb_apex (q : V) (s : Bool) : sideEmb q s q=none  := by change sideMap q s q=none; simp [sideMap]
theorem sideEmb_nonapex (q : V) (s : Bool) (v : {v:V//v≠q}) :
    sideEmb q s v.val=some (s,v)  := by change sideMap q s v.val=some (s,v); simp [sideMap,v.property]

variable [Fintype V]

theorem wedge_nonapex_neighbors (G : SimpleGraph V) (q : V) (s : Bool) (v : {v:V//v≠q}) :
    (wedge G q).neighborFinset (some (s,v))=(G.neighborFinset v.val).image (sideEmb q s) := by
  classical
  ext w
  rw [SimpleGraph.mem_neighborFinset,Finset.mem_image]
  constructor
  · intro h
    cases w with
    | none =>
      exact ⟨q,(G.mem_neighborFinset _ _).mpr h.1,sideEmb_apex q s⟩
    | some a =>
      have hs : s=a.1 := Option.some.inj (h.2.resolve_left (by simp) |>.resolve_left (by simp))
      exact ⟨a.2.val,(G.mem_neighborFinset _ _).mpr h.1,by rw [sideEmb_nonapex,hs]⟩
  · rintro ⟨a,ha,rfl⟩
    have h := (G.mem_neighborFinset _ _).mp ha
    refine ⟨by change G.Adj v.val (wedgeProj q (sideEmb q s a)); rw [sideEmb_proj];exact h,?_⟩
    by_cases he:a=q
    · subst a;exact Or.inr (Or.inl (sideEmb_apex q s))
    · exact Or.inr (Or.inr (by change some s=wedgeSide q (sideEmb q s a);rw [show sideEmb q s a=some (s,⟨a,he⟩) from sideEmb_nonapex q s ⟨a,he⟩];rfl))

theorem wedge_apex_neighbors (G : SimpleGraph V) (q : V) :
    (wedge G q).neighborFinset none=
      (G.neighborFinset q).image (sideEmb q false) ∪ (G.neighborFinset q).image (sideEmb q true) := by
  classical
  ext w
  rw [SimpleGraph.mem_neighborFinset,Finset.mem_union]
  simp only [Finset.mem_image]
  constructor
  · intro h
    cases w with
    | none => exact False.elim (G.loopless.irrefl _ h.1)
    | some a =>
      cases hs:a.1
      · exact Or.inl ⟨a.2.val,(G.mem_neighborFinset _ _).mpr h.1,by rw [sideEmb_nonapex,←hs]⟩
      · exact Or.inr ⟨a.2.val,(G.mem_neighborFinset _ _).mpr h.1,by rw [sideEmb_nonapex,←hs]⟩
  · rintro (⟨a,ha,rfl⟩|⟨a,ha,rfl⟩)
    · refine ⟨?_,Or.inl rfl⟩
      change G.Adj q (wedgeProj q (sideEmb q false a))
      rw [sideEmb_proj]
      exact (G.mem_neighborFinset _ _).mp ha
    · refine ⟨?_,Or.inl rfl⟩
      change G.Adj q (wedgeProj q (sideEmb q true a))
      rw [sideEmb_proj]
      exact (G.mem_neighborFinset _ _).mp ha

theorem wedge_apex_neighbor_disjoint (G : SimpleGraph V) (q : V) :
    Disjoint ((G.neighborFinset q).image (sideEmb q false)) ((G.neighborFinset q).image (sideEmb q true)) := by
  classical
  rw [Finset.disjoint_left]
  intro w hw hW
  obtain ⟨a,ha,he⟩ := Finset.mem_image.mp hw
  obtain ⟨b,hb,hE⟩ := Finset.mem_image.mp hW
  have hn : a≠q := (G.ne_of_adj ((G.mem_neighborFinset _ _).mp ha)).symm
  have hn' : b≠q := (G.ne_of_adj ((G.mem_neighborFinset _ _).mp hb)).symm
  have hEq : sideEmb q false a=sideEmb q true b := he.trans hE.symm
  have ha' := sideEmb_nonapex q false ⟨a,hn⟩
  have hb' := sideEmb_nonapex q true ⟨b,hn'⟩
  change sideEmb q false a=some (false,⟨a,hn⟩) at ha'
  change sideEmb q true b=some (true,⟨b,hn'⟩) at hb'
  rw [ha',hb'] at hEq
  exact Bool.false_ne_true (congrArg Prod.fst (Option.some.inj hEq))

theorem wedge_nonapex_degree (G : SimpleGraph V) (q : V) (s : Bool) (v : {v:V//v≠q}) :
    (wedge G q).degree (some (s,v))=G.degree v.val := by
  classical
  rw [←SimpleGraph.card_neighborFinset_eq_degree,wedge_nonapex_neighbors,
    Finset.card_image_of_injective _ (sideEmb q s).injective,SimpleGraph.card_neighborFinset_eq_degree]

theorem wedge_apex_degree (G : SimpleGraph V) (q : V) :
    (wedge G q).degree none=2*G.degree q := by
  classical
  rw [←SimpleGraph.card_neighborFinset_eq_degree,wedge_apex_neighbors,
    Finset.card_union_of_disjoint (wedge_apex_neighbor_disjoint G q),
    Finset.card_image_of_injective _ (sideEmb q false).injective,
    Finset.card_image_of_injective _ (sideEmb q true).injective,
    SimpleGraph.card_neighborFinset_eq_degree]
  omega

theorem wedge_card (q : V) : Fintype.card (WedgeV q)=2*Fintype.card V-1 := by
  classical
  have hc : Fintype.card {v:V//v≠q}=Fintype.card V-1 := by
    rw [Fintype.card_subtype_compl (fun v:V=>v=q), Fintype.card_subtype_eq]
  have : Nonempty V := ⟨q⟩
  have hpos := Fintype.card_pos (α:=V)
  rw [Fintype.card_option,Fintype.card_prod,Fintype.card_bool,hc]
  omega

end Eastern.RouteWedge

namespace Eastern.RouteWedge
open Finset SimpleGraph
open scoped Classical
noncomputable section

variable {V W : Type}

/-- All steps of a walk in a graph padded by isolates stay in the embedded range. -/
theorem tail_in_range (J : SimpleGraph W) (f : W ↪ V) {a b z : V}
    (p : (J.map f).Walk a b) (hz : z ∈ p.support.tail) : z ∈ Set.range f := by
  induction p with
  | nil => simp at hz
  | @cons a c b h p ih =>
    simp only [Walk.support_cons, List.tail_cons] at hz
    rw [← p.cons_tail_support] at hz
    rcases List.mem_cons.mp hz with rfl | ht
    · obtain ⟨_, j, _, _, he⟩ := (map_adj f J _ _).mp h
      exact ⟨j, he⟩
    · exact ih ht

theorem padded_clean [Nonempty W] {J : SimpleGraph W} (h : ¬ Dyadic J)
    (f : W ↪ V) : ¬ Dyadic (J.map f) := by
  let r := Function.invFun f
  have inv : Function.LeftInverse r f := Function.leftInverse_invFun f.injective
  let φ : J.map f →g J := ⟨r, by
    intro a b hab
    obtain ⟨i,j,hij,rfl,rfl⟩ := (map_adj f J _ _).mp hab
    rwa [inv i, inv j]⟩
  rintro ⟨k, hk, a, p, hc, hl⟩
  apply h
  refine ⟨k,hk,φ a,p.map φ,?_,by rw [Walk.length_map, hl]⟩
  apply Walk.isCycle_iff_isPath_tail_and_le_length.mpr
  refine ⟨?_, by rw [Walk.length_map]; exact hc.three_le_length⟩
  rw [Walk.isPath_def, Walk.support_tail_of_not_nil _]
  · rw [Walk.support_map, ← List.map_tail]
    apply List.Nodup.map_on _ hc.support_nodup
    intro x hx y hy eq
    obtain ⟨i, rfl⟩ := tail_in_range J f p hx
    obtain ⟨j, rfl⟩ := tail_in_range J f p hy
    change r (f i) = r (f j) at eq
    rw [inv i, inv j] at eq
    rw [eq]
  · intro hn
    have hz := Walk.length_eq_zero_iff.mpr hn
    rw [Walk.length_map] at hz
    have := hc.three_le_length
    omega

/-- A comparison graph on any smaller finite type contradicts the padded
    minimum. The hypotheses are only on the order of the host. -/
theorem compare [Fintype V] {G : SimpleGraph V} (g : Least G)
    [Fintype W] [Nonempty W] (J : SimpleGraph W) (h : ¬ Dyadic J)
    (lt : Fintype.card W < Fintype.card V) (d : ∀ a, 3 ≤ J.degree a) : False := by
  obtain ⟨f⟩ := Function.Embedding.nonempty_of_card_le lt.le
  let S := univ.image f
  have hs : S.Nonempty := univ_nonempty.image f
  have size : S.card = Fintype.card W := by rw [card_image_of_injective _ f.injective, card_univ]
  obtain ⟨x, hx, low⟩ := g.small (J.map f) (padded_clean h f) S hs (by rw [size]; exact lt)
  obtain ⟨i, _, rfl⟩ := mem_image.mp hx
  have nd : J.degree i ≤ cnt (J.map f) S (f i) := by
    rw [← J.card_neighborFinset_eq_degree]
    unfold cnt
    apply Finset.card_le_card_of_injOn f _ f.injective.injOn
    intro j hj
    exact (@Finset.mem_filter V ((J.map f).Adj (f i)) (fun _ => Classical.propDecidable _) S (f j)).mpr ⟨mem_image.mpr ⟨j, mem_univ _, rfl⟩,
      map_adj_apply.mpr ((J.mem_neighborFinset i j).mp hj)⟩
  have := d i
  omega

theorem degree_restrict (K : SimpleGraph W) (S : Finset W) (x : ↥S) :
    (K.induce (S : Set W)).degree x = cnt K S x.val := by
  rw [← SimpleGraph.card_neighborFinset_eq_degree, ← Finset.card_map
    (Function.Embedding.subtype (· ∈ (S : Set W)))]
  unfold cnt
  congr 1
  ext y
  simp [and_comm, Finset.mem_map]

theorem restrict_clean {K : SimpleGraph W} (h : ¬ Dyadic K) (S : Finset W) :
    ¬ Dyadic (K.induce (S : Set W)) := by
  let f : (K.induce (S : Set W)) ↪g K := Embedding.induce _
  rintro ⟨k, hk, a, p, hc, hl⟩
  exact h ⟨k, hk, f a, p.map f.toHom, hc.map f.injective, by rw [Walk.length_map, hl]⟩

/-- Glue at a vertex of degree at least two. The two copies need not be
    subgraphs of the host. They come from the dyadic-free comparison graph. -/
theorem doubleCompare [Fintype V] {G : SimpleGraph V} (g : Least G)
    (K : SimpleGraph W) (h : ¬ Dyadic K) (S : Finset W)
    (size : 2*S.card ≤ Fintype.card V) (q : W) (hq : q ∈ S)
    (two : 2 ≤ cnt K S q)
    (rest : ∀ v ∈ S, v ≠ q → 3 ≤ cnt K S v) : False := by
  let J : SimpleGraph ↥S := K.induce (S : Set W)
  let u : ↥S := ⟨q,hq⟩
  have cleanJ : ¬ Dyadic J := restrict_clean h S
  have deg (x : ↥S) : J.degree x = cnt K S x.val := degree_restrict K S x
  have cleanW : ¬ Dyadic (wedge J u) := by
    rintro ⟨k, hk, a, p, hc, hl⟩
    obtain ⟨v, p', hc', hlen⟩ := wedge_cycle J u p hc
    exact cleanJ ⟨k,hk,v,p',hc',hlen.trans hl⟩
  have degW : ∀ a, 3 ≤ (wedge J u).degree a := by
    intro a
    cases a with
    | none =>
      rw [wedge_apex_degree]
      erw [deg]
      change 3 ≤ 2 * cnt K S q
      omega
    | some a =>
      rw [wedge_nonapex_degree]
      erw [deg]
      exact rest _ a.2.val.property (fun he => a.2.property (Subtype.ext he))
  apply compare g (wedge J u) cleanW _ degW
  rw [wedge_card, Fintype.card_coe]
  have : 0 < S.card := Finset.card_pos.mpr ⟨q,hq⟩
  omega

/-- A terminal can be exceptional even at degree one. Delete it if it is a
    leaf and then glue at the unique neighbor, which still has degree ≥2.
    The host minimum is unrestricted throughout. -/
theorem oneException [Fintype V] {G : SimpleGraph V} (g : Least G)
    (K : SimpleGraph W) (h : ¬ Dyadic K) (S : Finset W)
    (size : 2*S.card ≤ Fintype.card V) (nonempty : S.Nonempty)
    (p : W) (positive : p ∈ S → 1 ≤ cnt K S p)
    (rest : ∀ v ∈ S, v ≠ p → 3 ≤ cnt K S v) : False := by
  by_cases hp : p ∈ S
  · by_cases high : 2 ≤ cnt K S p
    · exact doubleCompare g K h S size p hp high rest
    have one : cnt K S p = 1 := by have := positive hp; omega
    obtain ⟨q, hq⟩ := Finset.card_eq_one.mp one
    have qinfo : q ∈ S ∧ K.Adj p q := mem_filter.mp (by rw [hq]; simp)
    have qdeg := rest q qinfo.1 qinfo.2.ne.symm
    have qmem : q ∈ S.erase p := mem_erase.mpr ⟨qinfo.2.ne.symm, qinfo.1⟩
    refine doubleCompare g K h (S.erase p) ?_ q qmem ?_ ?_
    · exact (Nat.mul_le_mul_left _ (Finset.card_le_card (erase_subset _ _))).trans size
    · unfold cnt
      rw [Finset.filter_erase, Finset.card_erase_of_mem
        (Finset.mem_filter.mpr ⟨hp, qinfo.2.symm⟩)]
      unfold cnt at qdeg
      omega
    · intro v hv ne
      obtain ⟨vp, hs⟩ := mem_erase.mp hv
      have no : p ∉ S.filter (K.Adj v) := by
        intro he
        have h' : v ∈ S.filter (K.Adj p) :=
          mem_filter.mpr ⟨hs, (mem_filter.mp he).2.symm⟩
        rw [hq] at h'
        exact ne (mem_singleton.mp h')
      unfold cnt
      rw [Finset.filter_erase, Finset.erase_eq_of_notMem no]
      exact rest _ hs vp
  · obtain ⟨q, hq⟩ := nonempty
    have full (v : W) (hv : v ∈ S) : 3 ≤ cnt K S v :=
      rest _ hv (fun eq => hp (eq ▸ hv))
    exact doubleCompare g K h S size q hq ((by decide : 2 ≤ 3).trans (full q hq))
      (fun v hv _ => full v hv)

end
end Eastern.RouteWedge
