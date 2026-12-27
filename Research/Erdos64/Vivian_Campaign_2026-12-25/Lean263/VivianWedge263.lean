import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
namespace Vivian263
open Finset SimpleGraph
open scoped Classical
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [DecidableEq V]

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

#print axioms wedge_cycle
end Vivian263

namespace Vivian263
open Finset SimpleGraph
open scoped Classical
variable {V : Type*} [Fintype V] [DecidableEq V]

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
  haveI : Nonempty V := ⟨q⟩
  have hpos := Fintype.card_pos (α:=V)
  rw [Fintype.card_option,Fintype.card_prod,Fintype.card_bool,hc]
  omega

/-- Exact one-defect comparison of order 2s-1: gluing the two
bivalent vertices gives degree four and preserves every cycle length. -/
theorem one_defect_wedge (G : SimpleGraph V) (q : V)
    (hq : 2≤G.degree q) (hd : ∀v,v≠q→3≤G.degree v)
    (hNo : ¬∃k : Nat,2≤k∧∃ v : V,∃p : G.Walk v v,p.IsCycle∧p.length=2^k) :
    ∃ n : Nat,0<n∧n=2*Fintype.card V-1∧∃ J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)∧
      (¬∃k : Nat,2≤k∧∃v : Fin n,∃p : J.Walk v v,p.IsCycle∧p.length=2^k) := by
  classical
  let K := wedge G q
  have hK : ∀v,3≤K.degree v := by
    intro v
    cases v with
    | none => rw [wedge_apex_degree];omega
    | some a => rw [wedge_nonapex_degree];exact hd a.2.val a.2.property
  let e := Fintype.equivFin (WedgeV q)
  let J := K.comap e.symm
  have hIso : J≃g K := Iso.comap e.symm K
  haveI : Nonempty (WedgeV q) := ⟨none⟩
  refine ⟨Fintype.card (WedgeV q),Fintype.card_pos,wedge_card q,J,?_,?_⟩
  · intro v
    rw [← hIso.degree_eq]
    exact hK _
  · rintro ⟨k,hk,v,p,hp,hl⟩
    obtain ⟨a,p',hcyc,hval⟩ := wedge_cycle G q (p.map hIso.toHom) (hp.map hIso.injective)
    exact hNo ⟨k,hk,a,p',hcyc,by rw [hval,Walk.length_map,hl]⟩

#print axioms one_defect_wedge
end Vivian263
